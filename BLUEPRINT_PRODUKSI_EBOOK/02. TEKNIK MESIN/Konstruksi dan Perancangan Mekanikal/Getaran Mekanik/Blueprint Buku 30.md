<h1>Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan</h1>

<h2>Daftar Bab Buku 30</h2>

<p><strong>Batas Cakupan:</strong> Persamaan gerak MDOF; matriks massa, matriks kekakuan (koefisien pengaruh), dan matriks peredam; contoh sistem 2DOF bergandengan; eigenvalue dan eigenvector tingkat pengantar; frekuensi alami dan bentuk modus (mode shape); koordinat utama (modal coordinates); peredam getaran dinamis (dynamic vibration absorber) dan pendekatan Dunkerley–Rayleigh tingkat pengantar. TIDAK membahas analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding; prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal).</p>

<details>
<summary><h2>Bab 1: Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan; Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan; Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan; Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Pada akhir subbab, pembaca sanggup membedakan persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi dari simbol dan memilih pendekatan yang tepat untuk masing-masing di dalam persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan</li>
    <li>Kegiatan pokok: menyelaraskan lambang pada gambar dan lembar hitung</li>
    <li>Data kunci: tegangan izin (MPa), jari-jari fillet (mm), putaran poros (rpm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, Simbol, dan Satuannya dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi; simbol; dan Satuannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, Simbol, dan Satuannya bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, Simbol, dan Satuannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan diambil kasus yang memuat persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, lalu persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, Simbol, dan Satuannya dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, Simbol, dan Satuannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, Simbol, dan Satuannya meletakkan bekal bagi seluruh rangkaian persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Ke depan, hasilnya diteruskan ke "Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan</li>
    <li>Kegiatan pokok: mencatat asumsi beban, tumpuan, dan material pendampingnya</li>
    <li>Data kunci: faktor beban aplikasi, sifat material pada suhu kerja, faktor beban aplikasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan yang memuat persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan hanya dibahas dari sisi persamaan kerja dan asumsinya. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan</li>
    <li>Kegiatan pokok: menyusun langkah dari masukan menuju keluaran</li>
    <li>Data kunci: margin terhadap batas izin, pemilihan ukuran awal dari tabel, ukuran akhir siap gambar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan yang memuat persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Pada akhir subbab, pembaca sanggup membedakan persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dari grafik Standar dan memilih pendekatan yang tepat untuk masing-masing di dalam persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan</li>
    <li>Kegiatan pokok: mencantumkan edisi standar dan nomor tabel yang dipakai</li>
    <li>Data kunci: baris beban terdekat, daerah larangan ekstrapolasi, interpolasi antarbaris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan diambil kasus yang memuat persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel, lalu persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan</li>
    <li>Kegiatan pokok: memeriksa beban puncak dan beban normal secara terpisah</li>
    <li>Data kunci: pencatatan angka penentu, batas defleksi fungsional, kriteria kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan diambil kasus yang memuat persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman, lalu persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan untuk dipakai pada bab berikutnya, "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan persamaan Gerak Sistem Dua Derajat Kebebasan Bergandengan dengan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh; Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh; Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh; Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai matriks Massa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk matriks Massa</li>
    <li>Pokok matriks Kekakuan dari Koefisien Pengaruh pada subbab ini</li>
    <li>Kegiatan pokok: memindahkan satuan kepala kolom ke lembar hitung</li>
    <li>Data kunci: catatan kaki tabel, nomor tabel dan edisi standar, daerah larangan ekstrapolasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Unsur istilah yang menyusunnya (matriks Massa; matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh yang memuat matriks Massa: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada matriks Massa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel dan Grafik Standar meletakkan bekal bagi seluruh rangkaian matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Ke depan, hasilnya diteruskan ke "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil matriks Massa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk matriks Massa</li>
    <li>Pokok matriks Kekakuan dari Koefisien Pengaruh pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa beban puncak dan beban normal secara terpisah</li>
    <li>Data kunci: tegangan kerja terbesar, batas suhu operasi, kriteria kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Unsur istilah yang menyusunnya (matriks Massa; matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh diambil kasus yang memuat matriks Massa, lalu matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data matriks Massa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah batas aman dan faktor keamanan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil matriks Massa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk matriks Massa</li>
    <li>Pokok matriks Kekakuan dari Koefisien Pengaruh pada subbab ini</li>
    <li>Kegiatan pokok: menangani mode tak teramati dengan perhitungan umur</li>
    <li>Data kunci: perubahan warna permukaan, jadwal pemeriksaan berkala, keausan berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Pembaca dikenalkan pada kosakata pokoknya — matriks Massa; matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh yang memuat matriks Massa: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada matriks Massa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Pada akhir subbab, pembaca sanggup membedakan matriks Massa dari matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan dan memilih pendekatan yang tepat untuk masing-masing di dalam matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk matriks Massa</li>
    <li>Pokok matriks Kekakuan dari Koefisien Pengaruh pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa suaian poros dan rumah menurut katalog</li>
    <li>Data kunci: perkakas pemasangan, alasan kandidat gugur, kode seri katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — matriks Massa; matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh yang memuat matriks Massa: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada matriks Massa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai matriks Massa — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk matriks Massa</li>
    <li>Pokok matriks Kekakuan dari Koefisien Pengaruh pada subbab ini</li>
    <li>Kegiatan pokok: memburu sumber selisih dari satuan dan kondisi batas</li>
    <li>Data kunci: nama pemeriksa dan tanggal, nama pemeriksa dan tanggal, keputusan terima atau hitung ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Getaran Mekanik — resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Pembaca dikenalkan pada kosakata pokoknya — matriks Massa; matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh diambil kasus yang memuat matriks Massa, lalu matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data matriks Massa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh dengan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara matriks Massa dan matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok matriks Massa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk matriks Massa</li>
    <li>Pokok matriks Kekakuan dari Koefisien Pengaruh pada subbab ini</li>
    <li>Kegiatan pokok: membatasi koreksi setempat pada kesalahan yang tidak merambat</li>
    <li>Data kunci: jejak kesalahan pada angka lain, tanda tegangan terbalik, diameter dalam dan luar tertukar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (matriks Massa; matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh yang memuat matriks Massa: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada matriks Massa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh untuk dipakai pada bab berikutnya, "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada matriks Massa dan Matriks Kekakuan dari Koefisien Pengaruh: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar; Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar; Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar; Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Pada akhir subbab, pembaca sanggup membedakan matriks Peredam dari asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan dan memilih pendekatan yang tepat untuk masing-masing di dalam matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk matriks Peredam</li>
    <li>Pokok asumsi Peredam Sebanding Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menulis daftar kandidat gugur beserta alasan teknisnya</li>
    <li>Data kunci: alasan kandidat gugur, perkakas pemasangan, ketersediaan suku cadang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (matriks Peredam; asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar yang memuat matriks Peredam: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada matriks Peredam diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar hanya dibahas dari sisi pemilihan dari katalog pabrikan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan meletakkan bekal bagi seluruh rangkaian matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Ke depan, hasilnya diteruskan ke "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai matriks Peredam — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk matriks Peredam</li>
    <li>Pokok asumsi Peredam Sebanding Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan toleransi selisih sebelum membandingkan dua hasil</li>
    <li>Data kunci: kondisi batas idealisasi, toleransi selisih persen, rumus perkiraan kasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — matriks Peredam; asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus matriks Peredam dari awal sampai akhir: rumusan soal, penerapan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data matriks Peredam yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar hanya dibahas dari sisi pemeriksaan silang hitungan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem isolasi mulai efektif di atas akar 2 kali fn, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Pada akhir subbab, pembaca sanggup membedakan matriks Peredam dari asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan memilih pendekatan yang tepat untuk masing-masing di dalam matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk matriks Peredam</li>
    <li>Pokok asumsi Peredam Sebanding Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menempatkan deteksi dini sebelum tahap perakitan dimulai</li>
    <li>Data kunci: koreksi setempat yang sah, baris tabel bergeser, satuan tertukar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dipahami mengikuti pakem kelompok Getaran Mekanik — resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Unsur istilah yang menyusunnya (matriks Peredam; asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel bertumpu pada pakem kelompok ini: isolasi mulai efektif di atas akar 2 kali fn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar diambil kasus yang memuat matriks Peredam, lalu matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data matriks Peredam dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, kekeliruan khas pembaca adalah tertukar antara matriks Peredam dan asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil matriks Peredam dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk matriks Peredam</li>
    <li>Pokok asumsi Peredam Sebanding Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menjadikan ketersediaan suku cadang penentu akhir kandidat setara</li>
    <li>Data kunci: penentu akhir suku cadang, rekaman alasan teknis, biaya dan ketersediaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (matriks Peredam; asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir; alasan Teknisnya) diurai lebih dulu, sebab kekeliruan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: isolasi mulai efektif di atas akar 2 kali fn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar diambil kasus yang memuat matriks Peredam, lalu matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data matriks Peredam dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada keputusan desain akhir untuk matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil matriks Peredam dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk matriks Peredam</li>
    <li>Pokok asumsi Peredam Sebanding Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan penulisan huruf Yunani dan cara bacanya</li>
    <li>Data kunci: diameter nominal (mm), modul atau diametral pitch, torsi terpasang (N·m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (matriks Peredam; asumsi Peredam Sebanding Tingkat Pengantar: Notasi; simbol) diurai lebih dulu, sebab kekeliruan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar diambil kasus yang memuat matriks Peredam, lalu matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data matriks Peredam dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar dengan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai matriks Peredam — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk matriks Peredam</li>
    <li>Pokok asumsi Peredam Sebanding Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menjelaskan makna fisik perubahan tanda hasil persamaan</li>
    <li>Data kunci: rentang putaran operasi, kondisi tumpuan ujung, pengaruh beban kejut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Pembaca dikenalkan pada kosakata pokoknya — matriks Peredam; asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus matriks Peredam dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data matriks Peredam yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok matriks Peredam tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk matriks Peredam</li>
    <li>Pokok asumsi Peredam Sebanding Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menutup hitungan dengan ukuran terpilih siap gambar kerja</li>
    <li>Data kunci: margin terhadap batas izin, pemeriksaan satuan tiap langkah, pemeriksaan tegangan yang terjadi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — matriks Peredam; asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar yang memuat matriks Peredam: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada matriks Peredam diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar untuk dipakai pada bab berikutnya, "Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada matriks Peredam dan Asumsi Peredam Sebanding Tingkat Pengantar: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (derajat kebebasan = jumlah koordinat bebas penentu gerak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus; Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus; Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus; Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Pada akhir subbab, pembaca sanggup membedakan masalah Nilai Eigen dari vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan memilih pendekatan yang tepat untuk masing-masing di dalam masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk masalah Nilai Eigen</li>
    <li>Pokok vektor Eigen untuk Frekuensi serta Bentuk Modus pada subbab ini</li>
    <li>Kegiatan pokok: menjadikan ketersediaan suku cadang penentu akhir kandidat setara</li>
    <li>Data kunci: margin keamanan terpilih, tanggal serta pemberi persetujuan, rekaman alasan teknis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — masalah Nilai Eigen; vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus diambil kasus yang memuat masalah Nilai Eigen, lalu masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data masalah Nilai Eigen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan Alasan Teknisnya meletakkan bekal bagi seluruh rangkaian masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Ke depan, hasilnya diteruskan ke "Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai masalah Nilai Eigen — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk masalah Nilai Eigen</li>
    <li>Pokok vektor Eigen untuk Frekuensi serta Bentuk Modus pada subbab ini</li>
    <li>Kegiatan pokok: memperbarui daftar notasi terhadap buku pegangan rujukan</li>
    <li>Data kunci: torsi terpasang (N·m), jari-jari fillet (mm), putaran poros (rpm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (masalah Nilai Eigen; vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi; simbol) diurai lebih dulu, sebab kekeliruan pada masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus masalah Nilai Eigen dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data masalah Nilai Eigen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok masalah Nilai Eigen tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk masalah Nilai Eigen</li>
    <li>Pokok vektor Eigen untuk Frekuensi serta Bentuk Modus pada subbab ini</li>
    <li>Kegiatan pokok: membedakan bentuk sederhana awal dan bentuk lengkap akhir</li>
    <li>Data kunci: asumsi beban statis ekivalen, beban kerja terukur, rentang putaran operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — masalah Nilai Eigen; vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus diambil kasus yang memuat masalah Nilai Eigen, lalu masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data masalah Nilai Eigen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai masalah Nilai Eigen — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk masalah Nilai Eigen</li>
    <li>Pokok vektor Eigen untuk Frekuensi serta Bentuk Modus pada subbab ini</li>
    <li>Kegiatan pokok: menulis urutan hitung agar dapat diulang perancang lain</li>
    <li>Data kunci: ukuran akhir siap gambar, ukuran akhir siap gambar, data beban dan putaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — masalah Nilai Eigen; vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus masalah Nilai Eigen dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data masalah Nilai Eigen yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Pada akhir subbab, pembaca sanggup membedakan masalah Nilai Eigen dari vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan memilih pendekatan yang tepat untuk masing-masing di dalam masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk masalah Nilai Eigen</li>
    <li>Pokok vektor Eigen untuk Frekuensi serta Bentuk Modus pada subbab ini</li>
    <li>Kegiatan pokok: mencantumkan edisi standar dan nomor tabel yang dipakai</li>
    <li>Data kunci: baris beban terdekat, skala sumbu grafik, satuan kepala kolom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (masalah Nilai Eigen; vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus diambil kasus yang memuat masalah Nilai Eigen, lalu masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data masalah Nilai Eigen dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus untuk dipakai pada bab berikutnya, "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan masalah Nilai Eigen dan Vektor Eigen untuk Frekuensi serta Bentuk Modus dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan; Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan; Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan; Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dua Frekuensi Alami — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk dua Frekuensi Alami</li>
    <li>Pokok dua Bentuk Modus Sistem Bergandengan pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa hasil antara pada tiap pemberhentian langkah</li>
    <li>Data kunci: pemeriksaan defleksi atau kekakuan, pemeriksaan satuan tiap langkah, pembulatan ukuran ke standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (dua Frekuensi Alami; dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan yang memuat dua Frekuensi Alami: diketahui dan ditanyakan ditulis lebih dulu, pakem derajat kebebasan = jumlah koordinat bebas penentu gerak diterapkan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dua Frekuensi Alami diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah meletakkan bekal bagi seluruh rangkaian dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Ke depan, hasilnya diteruskan ke "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Pada akhir subbab, pembaca sanggup membedakan dua Frekuensi Alami dari dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan memilih pendekatan yang tepat untuk masing-masing di dalam dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk dua Frekuensi Alami</li>
    <li>Pokok dua Bentuk Modus Sistem Bergandengan pada subbab ini</li>
    <li>Kegiatan pokok: membaca kurva tanpa meneruskan keluar rentang datanya</li>
    <li>Data kunci: satuan kepala kolom, satuan kepala kolom, pembulatan ke arah aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — dua Frekuensi Alami; dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel; grafik Standar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan diambil kasus yang memuat dua Frekuensi Alami, lalu dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dua Frekuensi Alami dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Pada akhir subbab, pembaca sanggup membedakan dua Frekuensi Alami dari dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan memilih pendekatan yang tepat untuk masing-masing di dalam dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk dua Frekuensi Alami</li>
    <li>Pokok dua Bentuk Modus Sistem Bergandengan pada subbab ini</li>
    <li>Kegiatan pokok: menaikkan faktor pada bagian yang tak terperiksa selama layanan</li>
    <li>Data kunci: tegangan luluh material, faktor keamanan beban tak pasti, tegangan luluh material</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — dua Frekuensi Alami; dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan diambil kasus yang memuat dua Frekuensi Alami, lalu dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data dua Frekuensi Alami dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Pada akhir subbab, pembaca sanggup membedakan dua Frekuensi Alami dari dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah dan memilih pendekatan yang tepat untuk masing-masing di dalam dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk dua Frekuensi Alami</li>
    <li>Pokok dua Bentuk Modus Sistem Bergandengan pada subbab ini</li>
    <li>Kegiatan pokok: memilih perubahan desain pencegah yang paling menurunkan risiko</li>
    <li>Data kunci: keausan berlebih, jadwal pemeriksaan berkala, umur pakai tersisa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — dua Frekuensi Alami; dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus dua Frekuensi Alami dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data dua Frekuensi Alami yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai dua Frekuensi Alami — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk dua Frekuensi Alami</li>
    <li>Pokok dua Bentuk Modus Sistem Bergandengan pada subbab ini</li>
    <li>Kegiatan pokok: menandai baris katalog beserta kapasitas dan batas putarannya</li>
    <li>Data kunci: ukuran pasang dan suaian, kelas toleransi komponen, kode seri katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — dua Frekuensi Alami; dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan yang memuat dua Frekuensi Alami: diketahui dan ditanyakan ditulis lebih dulu, pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) diterapkan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dua Frekuensi Alami diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok dua Frekuensi Alami tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk dua Frekuensi Alami</li>
    <li>Pokok dua Bentuk Modus Sistem Bergandengan pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan toleransi selisih sebelum membandingkan dua hasil</li>
    <li>Data kunci: keputusan terima atau hitung ulang, catatan pada lembar hitung, catatan pada lembar hitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — dua Frekuensi Alami; dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan yang memuat dua Frekuensi Alami: diketahui dan ditanyakan ditulis lebih dulu, pakem derajat kebebasan = jumlah koordinat bebas penentu gerak diterapkan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada dua Frekuensi Alami diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan untuk dipakai pada bab berikutnya, "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada dua Frekuensi Alami dan Dua Bentuk Modus Sistem Bergandengan: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak; Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak; Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak; Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai koordinat Utama (Modal Coordinates) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk koordinat Utama (Modal Coordinates)</li>
    <li>Pokok pemisahan Persamaan Gerak pada subbab ini</li>
    <li>Kegiatan pokok: mengurutkan penyebab lapangan dari yang termudah diperiksa</li>
    <li>Data kunci: deformasi permanen, pola kegagalan tipikal, perubahan warna permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — koordinat Utama (Modal Coordinates); pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak yang memuat koordinat Utama (Modal Coordinates): diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada koordinat Utama (Modal Coordinates) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah mode gagal yang dicegah pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah meletakkan bekal bagi seluruh rangkaian koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Ke depan, hasilnya diteruskan ke "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Pada akhir subbab, pembaca sanggup membedakan koordinat Utama (Modal Coordinates) dari pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan dan memilih pendekatan yang tepat untuk masing-masing di dalam koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk koordinat Utama (Modal Coordinates)</li>
    <li>Pokok pemisahan Persamaan Gerak pada subbab ini</li>
    <li>Kegiatan pokok: mencatat syarat pelumasan awal dan perkakas pemasangannya</li>
    <li>Data kunci: kapasitas beban dinamis, kode seri katalog, ketersediaan suku cadang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (koordinat Utama (Modal Coordinates); pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak diambil kasus yang memuat koordinat Utama (Modal Coordinates), lalu koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data koordinat Utama (Modal Coordinates) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak hanya dibahas dari sisi pemilihan dari katalog pabrikan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak dengan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Pada akhir subbab, pembaca sanggup membedakan koordinat Utama (Modal Coordinates) dari pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan dan memilih pendekatan yang tepat untuk masing-masing di dalam koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk koordinat Utama (Modal Coordinates)</li>
    <li>Pokok pemisahan Persamaan Gerak pada subbab ini</li>
    <li>Kegiatan pokok: memburu sumber selisih dari satuan dan kondisi batas</li>
    <li>Data kunci: sumber selisih utama, nama pemeriksa dan tanggal, pemeriksaan orde besaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — koordinat Utama (Modal Coordinates); pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus koordinat Utama (Modal Coordinates) dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data koordinat Utama (Modal Coordinates) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak hanya dibahas dari sisi pemeriksaan silang hitungan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem isolasi mulai efektif di atas akar 2 kali fn, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Pada akhir subbab, pembaca sanggup membedakan koordinat Utama (Modal Coordinates) dari pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan memilih pendekatan yang tepat untuk masing-masing di dalam koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk koordinat Utama (Modal Coordinates)</li>
    <li>Pokok pemisahan Persamaan Gerak pada subbab ini</li>
    <li>Kegiatan pokok: menyusun daftar periksa satu halaman sebelum gambar dilepas</li>
    <li>Data kunci: arah beban terbalik, koreksi setempat yang sah, arah beban terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — koordinat Utama (Modal Coordinates); pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus koordinat Utama (Modal Coordinates) dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data koordinat Utama (Modal Coordinates) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok koordinat Utama (Modal Coordinates) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk koordinat Utama (Modal Coordinates)</li>
    <li>Pokok pemisahan Persamaan Gerak pada subbab ini</li>
    <li>Kegiatan pokok: membandingkan kandidat pada kekuatan, biaya, dan ketersediaan</li>
    <li>Data kunci: alasan kandidat gugur, perbandingan antar-kandidat, biaya dan ketersediaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (koordinat Utama (Modal Coordinates); pemisahan Persamaan Gerak: Keputusan Desain Akhir; alasan Teknisnya) diurai lebih dulu, sebab kekeliruan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak yang memuat koordinat Utama (Modal Coordinates): diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada koordinat Utama (Modal Coordinates) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Pada akhir subbab, pembaca sanggup membedakan koordinat Utama (Modal Coordinates) dari pemisahan Persamaan Gerak: Notasi dan memilih pendekatan yang tepat untuk masing-masing di dalam koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk koordinat Utama (Modal Coordinates)</li>
    <li>Pokok pemisahan Persamaan Gerak pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa konsistensi dimensi satuan turunan</li>
    <li>Data kunci: lebar muka (mm), torsi terpasang (N·m), putaran poros (rpm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (koordinat Utama (Modal Coordinates); pemisahan Persamaan Gerak: Notasi; simbol) diurai lebih dulu, sebab kekeliruan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak yang memuat koordinat Utama (Modal Coordinates): diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada koordinat Utama (Modal Coordinates) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada notasi dan satuan untuk koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil koordinat Utama (Modal Coordinates) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk koordinat Utama (Modal Coordinates)</li>
    <li>Pokok pemisahan Persamaan Gerak pada subbab ini</li>
    <li>Kegiatan pokok: mencatat asumsi beban, tumpuan, dan material pendampingnya</li>
    <li>Data kunci: batas tegangan izin, asumsi beban statis ekivalen, rentang putaran operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — koordinat Utama (Modal Coordinates); pemisahan Persamaan Gerak: Persamaan Kerja; asumsi Pemakaiannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak diambil kasus yang memuat koordinat Utama (Modal Coordinates), lalu koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data koordinat Utama (Modal Coordinates) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak untuk dipakai pada bab berikutnya, "Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan koordinat Utama (Modal Coordinates) dan Pemisahan Persamaan Gerak dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama; Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama; Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama; Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama</li>
    <li>Kegiatan pokok: menyusun daftar periksa satu halaman sebelum gambar dilepas</li>
    <li>Data kunci: baris tabel bergeser, satuan tertukar, daftar periksa satu halaman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Istilah penyusunnya — peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel meletakkan bekal bagi seluruh rangkaian peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Ke depan, hasilnya diteruskan ke "Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama</li>
    <li>Kegiatan pokok: merekam alasan keputusan untuk revisi berikutnya</li>
    <li>Data kunci: kemudahan pasang dan ganti, rekaman alasan teknis, kemudahan pasang dan ganti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Getaran Mekanik — resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Istilah penyusunnya — peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama diambil kasus yang memuat peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir, lalu peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama</li>
    <li>Kegiatan pokok: menetapkan penulisan huruf Yunani dan cara bacanya</li>
    <li>Data kunci: diameter nominal (mm), putaran poros (rpm), tegangan izin (MPa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi; simbol; dan Satuannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi dari awal sampai akhir: rumusan soal, penerapan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama</li>
    <li>Kegiatan pokok: memisahkan persamaan empiris dari persamaan analitis</li>
    <li>Data kunci: koefisien gesek permukaan kontak, rentang putaran operasi, beban kerja terukur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama diambil kasus yang memuat peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja, lalu peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama hanya dibahas dari sisi persamaan kerja dan asumsinya. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama</li>
    <li>Kegiatan pokok: menyusun langkah dari masukan menuju keluaran</li>
    <li>Data kunci: pengulangan hitung bila margin tipis, pemeriksaan defleksi atau kekakuan, data beban dan putaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Pembaca dikenalkan pada kosakata pokoknya — peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama yang memuat peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama untuk dipakai pada bab berikutnya, "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peredam Getaran Dinamis (Dynamic Vibration Absorber) pada Massa Utama: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya; Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya; Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya; Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penalaan Peredam Dinamis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk penalaan Peredam Dinamis</li>
    <li>Pokok pengaruh Massa Peredam terhadap Pita Kerjanya pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa dimensi tiap suku sebelum angka dimasukkan</li>
    <li>Data kunci: batas tegangan izin, rentang putaran operasi, distribusi beban tidak merata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — penalaan Peredam Dinamis; pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja; asumsi Pemakaiannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya yang memuat penalaan Peredam Dinamis: diketahui dan ditanyakan ditulis lebih dulu, pakem derajat kebebasan = jumlah koordinat bebas penentu gerak diterapkan pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada penalaan Peredam Dinamis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja dan Asumsi Pemakaiannya meletakkan bekal bagi seluruh rangkaian penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Ke depan, hasilnya diteruskan ke "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penalaan Peredam Dinamis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk penalaan Peredam Dinamis</li>
    <li>Pokok pengaruh Massa Peredam terhadap Pita Kerjanya pada subbab ini</li>
    <li>Kegiatan pokok: mengonversi satuan pada awal langkah hitung</li>
    <li>Data kunci: ukuran akhir siap gambar, pembulatan ukuran ke standar, pencatatan hasil antara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah dipahami mengikuti pakem kelompok Getaran Mekanik — isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — penalaan Peredam Dinamis; pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah bertumpu pada pakem kelompok ini: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya diambil kasus yang memuat penalaan Peredam Dinamis, lalu penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penalaan Peredam Dinamis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada prosedur hitung bertahap untuk penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya dengan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah, kekeliruan khas pembaca adalah tertukar antara penalaan Peredam Dinamis dan pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penalaan Peredam Dinamis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk penalaan Peredam Dinamis</li>
    <li>Pokok pengaruh Massa Peredam terhadap Pita Kerjanya pada subbab ini</li>
    <li>Kegiatan pokok: memilih baris tabel dari perpotongan dua besaran penentu</li>
    <li>Data kunci: nomor tabel dan edisi standar, daerah larangan ekstrapolasi, pembulatan ke arah aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Getaran Mekanik — isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — penalaan Peredam Dinamis; pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya diambil kasus yang memuat penalaan Peredam Dinamis, lalu penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penalaan Peredam Dinamis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penalaan Peredam Dinamis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk penalaan Peredam Dinamis</li>
    <li>Pokok pengaruh Massa Peredam terhadap Pita Kerjanya pada subbab ini</li>
    <li>Kegiatan pokok: merekam kriteria penentu, nilai kerja, dan margin tersisa</li>
    <li>Data kunci: kriteria kekakuan, batas suhu operasi, batas suhu operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — penalaan Peredam Dinamis; pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya diambil kasus yang memuat penalaan Peredam Dinamis, lalu penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penalaan Peredam Dinamis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya dengan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penalaan Peredam Dinamis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk penalaan Peredam Dinamis</li>
    <li>Pokok pengaruh Massa Peredam terhadap Pita Kerjanya pada subbab ini</li>
    <li>Kegiatan pokok: mengurutkan penyebab lapangan dari yang termudah diperiksa</li>
    <li>Data kunci: deformasi permanen, pola kegagalan tipikal, retak permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (penalaan Peredam Dinamis; pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya diambil kasus yang memuat penalaan Peredam Dinamis, lalu penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penalaan Peredam Dinamis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah mode gagal yang dicegah pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penalaan Peredam Dinamis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk penalaan Peredam Dinamis</li>
    <li>Pokok pengaruh Massa Peredam terhadap Pita Kerjanya pada subbab ini</li>
    <li>Kegiatan pokok: menulis daftar kandidat gugur beserta alasan teknisnya</li>
    <li>Data kunci: kapasitas beban dinamis, kelas toleransi komponen, perkakas pemasangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (penalaan Peredam Dinamis; pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya diambil kasus yang memuat penalaan Peredam Dinamis, lalu penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penalaan Peredam Dinamis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya untuk dipakai pada bab berikutnya, "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan penalaan Peredam Dinamis dan Pengaruh Massa Peredam terhadap Pita Kerjanya dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar; Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar; Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar; Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pendekatan Dunkerley dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk pendekatan Dunkerley</li>
    <li>Pokok rayleigh untuk Frekuensi Terendah Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: memilih faktor keamanan dari ketidakpastian beban dan material</li>
    <li>Data kunci: batas suhu operasi, kriteria kekakuan, pencatatan angka penentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — pendekatan Dunkerley; rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman; faktor Keamanannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar yang memuat pendekatan Dunkerley: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pendekatan Dunkerley diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman dan Faktor Keamanannya meletakkan bekal bagi seluruh rangkaian pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Ke depan, hasilnya diteruskan ke "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pendekatan Dunkerley — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk pendekatan Dunkerley</li>
    <li>Pokok rayleigh untuk Frekuensi Terendah Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menjadwalkan pemeriksaan sebelum tanda awal muncul</li>
    <li>Data kunci: deformasi permanen, pola kegagalan tipikal, panas berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (pendekatan Dunkerley; rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar yang memuat pendekatan Dunkerley: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pendekatan Dunkerley diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pendekatan Dunkerley tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk pendekatan Dunkerley</li>
    <li>Pokok rayleigh untuk Frekuensi Terendah Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menandai baris katalog beserta kapasitas dan batas putarannya</li>
    <li>Data kunci: syarat pelumasan awal, alasan kandidat gugur, batas putaran katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (pendekatan Dunkerley; rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pendekatan Dunkerley dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pendekatan Dunkerley yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pendekatan Dunkerley tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk pendekatan Dunkerley</li>
    <li>Pokok rayleigh untuk Frekuensi Terendah Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menahan hasil yang menyimpang jauh dari perkiraan kasar</li>
    <li>Data kunci: kondisi batas idealisasi, rumus perkiraan kasar, nama pemeriksa dan tanggal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (pendekatan Dunkerley; rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar diambil kasus yang memuat pendekatan Dunkerley, lalu pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pendekatan Dunkerley dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara pendekatan Dunkerley dan rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pendekatan Dunkerley dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk pendekatan Dunkerley</li>
    <li>Pokok rayleigh untuk Frekuensi Terendah Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: membatasi koreksi setempat pada kesalahan yang tidak merambat</li>
    <li>Data kunci: pemeriksaan sebelum rakit, satuan tertukar, koreksi setempat yang sah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (pendekatan Dunkerley; rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar yang memuat pendekatan Dunkerley: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pendekatan Dunkerley diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pendekatan Dunkerley tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk pendekatan Dunkerley</li>
    <li>Pokok rayleigh untuk Frekuensi Terendah Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menulis kandidat gugur beserta angka penyebab gugurnya</li>
    <li>Data kunci: syarat pembatal keputusan, penentu akhir suku cadang, penentu akhir suku cadang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — pendekatan Dunkerley; rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pendekatan Dunkerley dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pendekatan Dunkerley yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pendekatan Dunkerley tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk pendekatan Dunkerley</li>
    <li>Pokok rayleigh untuk Frekuensi Terendah Tingkat Pengantar pada subbab ini</li>
    <li>Kegiatan pokok: menuliskan indeks bawah pembeda nilai poros dan lubang</li>
    <li>Data kunci: jari-jari fillet (mm), kekasaran permukaan Ra (µm), jari-jari fillet (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — pendekatan Dunkerley; rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi; simbol — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pendekatan Dunkerley dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pendekatan Dunkerley yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar untuk dipakai pada bab berikutnya, "Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pendekatan Dunkerley dan Rayleigh untuk Frekuensi Terendah Tingkat Pengantar: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model; Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model; Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model; Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model</li>
    <li>Kegiatan pokok: menulis kesimpulan terima, bersyarat, atau hitung ulang</li>
    <li>Data kunci: keputusan terima atau hitung ulang, pembanding dua kriteria, nama pemeriksa dan tanggal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model yang memuat sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan meletakkan bekal bagi seluruh rangkaian sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Ke depan, hasilnya diteruskan ke "Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model</li>
    <li>Kegiatan pokok: menginventarisasi satuan tertukar dan baris tabel bergeser</li>
    <li>Data kunci: satuan tertukar, baris tabel bergeser, jejak kesalahan pada angka lain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Pada akhir subbab, pembaca sanggup membedakan sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dari alasan Teknisnya dan memilih pendekatan yang tepat untuk masing-masing di dalam sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model</li>
    <li>Kegiatan pokok: mengacu pada kriteria penentu hasil perhitungan</li>
    <li>Data kunci: penentu akhir suku cadang, biaya dan ketersediaan, kemudahan pasang dan ganti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir; alasan Teknisnya) diurai lebih dulu, sebab kekeliruan pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model diambil kasus yang memuat sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir, lalu sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada keputusan desain akhir untuk sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Pada akhir subbab, pembaca sanggup membedakan sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi dari simbol dan memilih pendekatan yang tepat untuk masing-masing di dalam sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model</li>
    <li>Kegiatan pokok: menuliskan indeks bawah pembeda nilai poros dan lubang</li>
    <li>Data kunci: diameter nominal (mm), modul atau diametral pitch, diameter nominal (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi; simbol; dan Satuannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model yang memuat sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model</li>
    <li>Kegiatan pokok: mencatat nomor persamaan rujukan pada buku pegangan</li>
    <li>Data kunci: faktor beban aplikasi, beban kerja terukur, distribusi beban tidak merata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model untuk dipakai pada bab berikutnya, "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sistem Rantai Massa Pegas Tiga Derajat Kebebasan sebagai Perluasan Model: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas; Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas; Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas; Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kopling Kekakuan melalui Poros tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk kopling Kekakuan melalui Poros</li>
    <li>Pokok kopling antar Dua Rotor Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: memperbarui daftar notasi terhadap buku pegangan rujukan</li>
    <li>Data kunci: torsi terpasang (N·m), torsi terpasang (N·m), diameter nominal (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Istilah penyusunnya — kopling Kekakuan melalui Poros; kopling antar Dua Rotor Sekilas: Notasi; simbol — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kopling Kekakuan melalui Poros dari awal sampai akhir: rumusan soal, penerapan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kopling Kekakuan melalui Poros yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya meletakkan bekal bagi seluruh rangkaian kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Ke depan, hasilnya diteruskan ke "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Pada akhir subbab, pembaca sanggup membedakan kopling Kekakuan melalui Poros dari kopling antar Dua Rotor Sekilas: Persamaan Kerja dan memilih pendekatan yang tepat untuk masing-masing di dalam kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk kopling Kekakuan melalui Poros</li>
    <li>Pokok kopling antar Dua Rotor Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: menjelaskan makna fisik perubahan tanda hasil persamaan</li>
    <li>Data kunci: distribusi beban tidak merata, sifat material pada suhu kerja, batas tegangan izin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Pembaca dikenalkan pada kosakata pokoknya — kopling Kekakuan melalui Poros; kopling antar Dua Rotor Sekilas: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas yang memuat kopling Kekakuan melalui Poros: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kopling Kekakuan melalui Poros diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Pada akhir subbab, pembaca sanggup membedakan kopling Kekakuan melalui Poros dari kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah dan memilih pendekatan yang tepat untuk masing-masing di dalam kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk kopling Kekakuan melalui Poros</li>
    <li>Pokok kopling antar Dua Rotor Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: mengembalikan langkah ke data masukan bila pemeriksaan gagal</li>
    <li>Data kunci: ukuran akhir siap gambar, pemeriksaan tegangan yang terjadi, pemeriksaan defleksi atau kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Istilah penyusunnya — kopling Kekakuan melalui Poros; kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas yang memuat kopling Kekakuan melalui Poros: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kopling Kekakuan melalui Poros diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kopling Kekakuan melalui Poros tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk kopling Kekakuan melalui Poros</li>
    <li>Pokok kopling antar Dua Rotor Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: memilih baris tabel dari perpotongan dua besaran penentu</li>
    <li>Data kunci: kurva faktor koreksi, satuan kepala kolom, skala sumbu grafik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — kopling Kekakuan melalui Poros; kopling antar Dua Rotor Sekilas: Pembacaan Tabel; grafik Standar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas yang memuat kopling Kekakuan melalui Poros: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kopling Kekakuan melalui Poros diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kopling Kekakuan melalui Poros tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk kopling Kekakuan melalui Poros</li>
    <li>Pokok kopling antar Dua Rotor Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: mencatat penolakan beserta angka pelanggarannya</li>
    <li>Data kunci: margin terhadap beban puncak, tegangan luluh material, margin terhadap beban puncak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — kopling Kekakuan melalui Poros; kopling antar Dua Rotor Sekilas: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas diambil kasus yang memuat kopling Kekakuan melalui Poros, lalu kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kopling Kekakuan melalui Poros dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah batas aman dan faktor keamanan pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kopling Kekakuan melalui Poros dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk kopling Kekakuan melalui Poros</li>
    <li>Pokok kopling antar Dua Rotor Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: menandai kegagalan berulang sebagai penyebab sistemik</li>
    <li>Data kunci: panas berlebih, pitting atau skor, jadwal pemeriksaan berkala</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Getaran Mekanik — isolasi mulai efektif di atas akar 2 kali fn. Pembaca dikenalkan pada kosakata pokoknya — kopling Kekakuan melalui Poros; kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas diambil kasus yang memuat kopling Kekakuan melalui Poros, lalu kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kopling Kekakuan melalui Poros dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah mode gagal yang dicegah pada kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas untuk dipakai pada bab berikutnya, "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan kopling Kekakuan melalui Poros dan Kopling antar Dua Rotor Sekilas dengan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin; Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin; Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin; Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin</li>
    <li>Kegiatan pokok: membaca kurva tanpa meneruskan keluar rentang datanya</li>
    <li>Data kunci: satuan kepala kolom, kurva faktor koreksi, kurva faktor koreksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel; grafik Standar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar diringkas oleh pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar meletakkan bekal bagi seluruh rangkaian kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Ke depan, hasilnya diteruskan ke "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin</li>
    <li>Kegiatan pokok: merekam kriteria penentu, nilai kerja, dan margin tersisa</li>
    <li>Data kunci: batas suhu operasi, kriteria kekakuan, margin terhadap beban puncak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: isolasi mulai efektif di atas akar 2 kali fn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin diambil kasus yang memuat kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman, lalu kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Pada akhir subbab, pembaca sanggup membedakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin</li>
    <li>Kegiatan pokok: menulis urutan kejadian menuju kerusakan total</li>
    <li>Data kunci: perubahan warna permukaan, pitting atau skor, pitting atau skor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah dari awal sampai akhir: rumusan soal, penerapan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada mode gagal yang dicegah untuk kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin</li>
    <li>Kegiatan pokok: memeriksa suaian poros dan rumah menurut katalog</li>
    <li>Data kunci: alternatif merek setara, alasan kandidat gugur, alternatif merek setara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan dari awal sampai akhir: rumusan soal, penerapan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Pada akhir subbab, pembaca sanggup membedakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin</li>
    <li>Kegiatan pokok: memburu sumber selisih dari satuan dan kondisi batas</li>
    <li>Data kunci: rumus perkiraan kasar, pembanding dua kriteria, sumber selisih utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin diambil kasus yang memuat kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan, lalu kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin hanya dibahas dari sisi pemeriksaan silang hitungan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Pada akhir subbab, pembaca sanggup membedakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin</li>
    <li>Kegiatan pokok: membesarkan akibat kesalahan terhadap margin yang tersedia</li>
    <li>Data kunci: satuan tertukar, diameter dalam dan luar tertukar, arah beban terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Pada akhir subbab, pembaca sanggup membedakan kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dari alasan Teknisnya dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin</li>
    <li>Kegiatan pokok: menjadikan ketersediaan suku cadang penentu akhir kandidat setara</li>
    <li>Data kunci: angka terpilih untuk gambar kerja, syarat pembatal keputusan, alasan kandidat gugur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin yang memuat kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan Membuang Kopling antar Derajat Kebebasan dalam Pemodelan Mesin untuk dipakai pada bab berikutnya, "Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23; Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23; Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23; Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai hubungan Sistem MDOF dengan Analisis Modal Buku 31 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk hubungan Sistem MDOF dengan Analisis Modal Buku 31</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menggugurkan kandidat yang ruang pasangnya tidak terpenuhi</li>
    <li>Data kunci: batas putaran katalog, kapasitas beban dinamis, kode seri katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — hubungan Sistem MDOF dengan Analisis Modal Buku 31; FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 yang memuat hubungan Sistem MDOF dengan Analisis Modal Buku 31: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan meletakkan bekal bagi seluruh rangkaian hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23. Ke depan, hasilnya diteruskan ke "Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk hubungan Sistem MDOF dengan Analisis Modal Buku 31</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menghitung pembanding dari rumus paling sederhana yang tersedia</li>
    <li>Data kunci: pembanding dua kriteria, kondisi batas idealisasi, keputusan terima atau hitung ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — hubungan Sistem MDOF dengan Analisis Modal Buku 31; FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 yang memuat hubungan Sistem MDOF dengan Analisis Modal Buku 31: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (derajat kebebasan = jumlah koordinat bebas penentu gerak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok hubungan Sistem MDOF dengan Analisis Modal Buku 31 tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk hubungan Sistem MDOF dengan Analisis Modal Buku 31</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menginventarisasi satuan tertukar dan baris tabel bergeser</li>
    <li>Data kunci: jejak kesalahan pada angka lain, jejak kesalahan pada angka lain, koreksi setempat yang sah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (hubungan Sistem MDOF dengan Analisis Modal Buku 31; FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 yang memuat hubungan Sistem MDOF dengan Analisis Modal Buku 31: diketahui dan ditanyakan ditulis lebih dulu, pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) diterapkan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (derajat kebebasan = jumlah koordinat bebas penentu gerak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk hubungan Sistem MDOF dengan Analisis Modal Buku 31</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menulis kandidat gugur beserta angka penyebab gugurnya</li>
    <li>Data kunci: biaya dan ketersediaan, alasan kandidat gugur, biaya dan ketersediaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (hubungan Sistem MDOF dengan Analisis Modal Buku 31; FEA Buku 23: Keputusan Desain Akhir; alasan Teknisnya) diurai lebih dulu, sebab kekeliruan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya diringkas oleh pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus hubungan Sistem MDOF dengan Analisis Modal Buku 31 dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data hubungan Sistem MDOF dengan Analisis Modal Buku 31 yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk hubungan Sistem MDOF dengan Analisis Modal Buku 31</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: membetulkan lambang yang tertukar sebelum hitungan dimulai</li>
    <li>Data kunci: lebar muka (mm), gaya tangensial (N), putaran poros (rpm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Notasi, Simbol, dan Satuannya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (hubungan Sistem MDOF dengan Analisis Modal Buku 31; FEA Buku 23: Notasi; simbol) diurai lebih dulu, sebab kekeliruan pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Notasi, Simbol, dan Satuannya bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Notasi, Simbol, dan Satuannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 diambil kasus yang memuat hubungan Sistem MDOF dengan Analisis Modal Buku 31, lalu hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Notasi, Simbol, dan Satuannya dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data hubungan Sistem MDOF dengan Analisis Modal Buku 31 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Notasi, Simbol, dan Satuannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 untuk dipakai pada bab berikutnya, "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan hubungan Sistem MDOF dengan Analisis Modal Buku 31 dan FEA Buku 23 dengan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis; Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis; Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis; Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok studi Penutup: Motor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk studi Penutup: Motor</li>
    <li>Pokok pompa di Atas Satu Pelat Fondasi Elastis pada subbab ini</li>
    <li>Kegiatan pokok: menulis kandidat gugur beserta angka penyebab gugurnya</li>
    <li>Data kunci: syarat pembatal keputusan, tanggal serta pemberi persetujuan, alasan kandidat gugur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Pembaca dikenalkan pada kosakata pokoknya — studi Penutup: Motor; pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya diringkas oleh pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus studi Penutup: Motor dari awal sampai akhir: rumusan soal, penerapan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data studi Penutup: Motor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada keputusan desain akhir untuk studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya meletakkan bekal bagi seluruh rangkaian studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Ke depan, hasilnya diteruskan ke "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Pada akhir subbab, pembaca sanggup membedakan studi Penutup: Motor dari pompa di Atas Satu Pelat Fondasi Elastis: Notasi dan memilih pendekatan yang tepat untuk masing-masing di dalam studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk studi Penutup: Motor</li>
    <li>Pokok pompa di Atas Satu Pelat Fondasi Elastis pada subbab ini</li>
    <li>Kegiatan pokok: menuliskan indeks bawah pembeda nilai poros dan lubang</li>
    <li>Data kunci: sudut tekan (derajat), jari-jari fillet (mm), diameter nominal (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — studi Penutup: Motor; pompa di Atas Satu Pelat Fondasi Elastis: Notasi; simbol — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus studi Penutup: Motor dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data studi Penutup: Motor yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil studi Penutup: Motor dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk studi Penutup: Motor</li>
    <li>Pokok pompa di Atas Satu Pelat Fondasi Elastis pada subbab ini</li>
    <li>Kegiatan pokok: menjelaskan makna fisik perubahan tanda hasil persamaan</li>
    <li>Data kunci: faktor beban aplikasi, distribusi beban tidak merata, sifat material pada suhu kerja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Getaran Mekanik — isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — studi Penutup: Motor; pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja; asumsi Pemakaiannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis diambil kasus yang memuat studi Penutup: Motor, lalu studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data studi Penutup: Motor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok studi Penutup: Motor tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk studi Penutup: Motor</li>
    <li>Pokok pompa di Atas Satu Pelat Fondasi Elastis pada subbab ini</li>
    <li>Kegiatan pokok: mengonversi satuan pada awal langkah hitung</li>
    <li>Data kunci: data beban dan putaran, pengulangan hitung bila margin tipis, pemeriksaan satuan tiap langkah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah dipahami mengikuti pakem kelompok Getaran Mekanik — isolasi mulai efektif di atas akar 2 kali fn. Unsur istilah yang menyusunnya (studi Penutup: Motor; pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis diambil kasus yang memuat studi Penutup: Motor, lalu studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data studi Penutup: Motor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada prosedur hitung bertahap untuk studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah, kekeliruan khas pembaca adalah tertukar antara studi Penutup: Motor dan pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil studi Penutup: Motor dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk studi Penutup: Motor</li>
    <li>Pokok pompa di Atas Satu Pelat Fondasi Elastis pada subbab ini</li>
    <li>Kegiatan pokok: membulatkan hasil bacaan ke arah yang aman</li>
    <li>Data kunci: daerah larangan ekstrapolasi, kolom putaran atau ukuran, kurva faktor koreksi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — studi Penutup: Motor; pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis yang memuat studi Penutup: Motor: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada studi Penutup: Motor diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Pada akhir subbab, pembaca sanggup membedakan studi Penutup: Motor dari pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan memilih pendekatan yang tepat untuk masing-masing di dalam studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk studi Penutup: Motor</li>
    <li>Pokok pompa di Atas Satu Pelat Fondasi Elastis pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan batas pengendali sebagai angka yang tegas</li>
    <li>Data kunci: margin terhadap beban puncak, batas suhu operasi, pencatatan angka penentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — isolasi mulai efektif di atas akar 2 kali fn. Unsur istilah yang menyusunnya (studi Penutup: Motor; pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis diambil kasus yang memuat studi Penutup: Motor, lalu studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data studi Penutup: Motor dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis untuk dipakai pada bab berikutnya, "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan studi Penutup: Motor dan Pompa di Atas Satu Pelat Fondasi Elastis dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa; Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa; Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa; Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Pada akhir subbab, pembaca sanggup membedakan latihan Menyusun Matriks Massa dari kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk latihan Menyusun Matriks Massa</li>
    <li>Pokok kekakuan Mesin Dua Massa pada subbab ini</li>
    <li>Kegiatan pokok: menulis urutan hitung agar dapat diulang perancang lain</li>
    <li>Data kunci: ukuran akhir siap gambar, margin terhadap batas izin, pencatatan hasil antara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah dipahami mengikuti pakem kelompok Getaran Mekanik — resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Unsur istilah yang menyusunnya (latihan Menyusun Matriks Massa; kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa diambil kasus yang memuat latihan Menyusun Matriks Massa, lalu latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan Menyusun Matriks Massa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah meletakkan bekal bagi seluruh rangkaian latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Ke depan, hasilnya diteruskan ke "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa dengan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah, kekeliruan khas pembaca adalah tertukar antara latihan Menyusun Matriks Massa dan kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok latihan Menyusun Matriks Massa tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk latihan Menyusun Matriks Massa</li>
    <li>Pokok kekakuan Mesin Dua Massa pada subbab ini</li>
    <li>Kegiatan pokok: membaca skala logaritmik memakai perbandingan nilai</li>
    <li>Data kunci: baris beban terdekat, daerah larangan ekstrapolasi, baris beban terdekat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Getaran Mekanik — resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Istilah penyusunnya — latihan Menyusun Matriks Massa; kekakuan Mesin Dua Massa: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa diambil kasus yang memuat latihan Menyusun Matriks Massa, lalu latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan Menyusun Matriks Massa dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar, kekeliruan khas pembaca adalah tertukar antara latihan Menyusun Matriks Massa dan kekakuan Mesin Dua Massa: Pembacaan Tabel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan Menyusun Matriks Massa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk latihan Menyusun Matriks Massa</li>
    <li>Pokok kekakuan Mesin Dua Massa pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa beban puncak dan beban normal secara terpisah</li>
    <li>Data kunci: kriteria kekakuan, syarat diterima atau ditolak, pencatatan angka penentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (latihan Menyusun Matriks Massa; kekakuan Mesin Dua Massa: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya diringkas oleh pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan Menyusun Matriks Massa dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan Menyusun Matriks Massa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah batas aman dan faktor keamanan pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Pada akhir subbab, pembaca sanggup membedakan latihan Menyusun Matriks Massa dari kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk latihan Menyusun Matriks Massa</li>
    <li>Pokok kekakuan Mesin Dua Massa pada subbab ini</li>
    <li>Kegiatan pokok: menangani mode tak teramati dengan perhitungan umur</li>
    <li>Data kunci: panas berlebih, retak permukaan, perubahan warna permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — latihan Menyusun Matriks Massa; kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan Menyusun Matriks Massa dari awal sampai akhir: rumusan soal, penerapan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan Menyusun Matriks Massa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Pada akhir subbab, pembaca sanggup membedakan latihan Menyusun Matriks Massa dari kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk latihan Menyusun Matriks Massa</li>
    <li>Pokok kekakuan Mesin Dua Massa pada subbab ini</li>
    <li>Kegiatan pokok: memastikan ketersediaan suku cadang selama umur mesin</li>
    <li>Data kunci: kode seri katalog, ketersediaan suku cadang, kapasitas beban dinamis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Istilah penyusunnya — latihan Menyusun Matriks Massa; kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa yang memuat latihan Menyusun Matriks Massa: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan Menyusun Matriks Massa diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa hanya dibahas dari sisi pemilihan dari katalog pabrikan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (derajat kebebasan = jumlah koordinat bebas penentu gerak); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Pada akhir subbab, pembaca sanggup membedakan latihan Menyusun Matriks Massa dari kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk latihan Menyusun Matriks Massa</li>
    <li>Pokok kekakuan Mesin Dua Massa pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan toleransi selisih sebelum membandingkan dua hasil</li>
    <li>Data kunci: pemeriksaan orde besaran, pemeriksaan orde besaran, kondisi batas idealisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — latihan Menyusun Matriks Massa; kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan Menyusun Matriks Massa dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan Menyusun Matriks Massa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan Menyusun Matriks Massa dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk latihan Menyusun Matriks Massa</li>
    <li>Pokok kekakuan Mesin Dua Massa pada subbab ini</li>
    <li>Kegiatan pokok: memisahkan kesalahan baca alat ukur dari kesalahan baca tabel</li>
    <li>Data kunci: koreksi setempat yang sah, baris tabel bergeser, jejak kesalahan pada angka lain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Unsur istilah yang menyusunnya (latihan Menyusun Matriks Massa; kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan Menyusun Matriks Massa dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan Menyusun Matriks Massa yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa untuk dipakai pada bab berikutnya, "Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Menyusun Matriks Massa dan Kekakuan Mesin Dua Massa. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus; Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus; Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus; Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus</li>
    <li>Kegiatan pokok: mengurutkan penyebab lapangan dari yang termudah diperiksa</li>
    <li>Data kunci: bunyi tidak normal, pitting atau skor, pola kegagalan tipikal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus yang memuat pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah mode gagal yang dicegah pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah meletakkan bekal bagi seluruh rangkaian pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Ke depan, hasilnya diteruskan ke "Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus</li>
    <li>Kegiatan pokok: menggugurkan kandidat yang ruang pasangnya tidak terpenuhi</li>
    <li>Data kunci: perkakas pemasangan, syarat pelumasan awal, batas putaran katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus</li>
    <li>Kegiatan pokok: menghitung pembanding dari rumus paling sederhana yang tersedia</li>
    <li>Data kunci: toleransi selisih persen, keputusan terima atau hitung ulang, toleransi selisih persen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus hanya dibahas dari sisi pemeriksaan silang hitungan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Pada akhir subbab, pembaca sanggup membedakan pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus</li>
    <li>Kegiatan pokok: menyusun daftar periksa satu halaman sebelum gambar dilepas</li>
    <li>Data kunci: daftar periksa satu halaman, diameter dalam dan luar tertukar, tanda tegangan terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus yang memuat pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah kesalahan penerapan di bengkel pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus</li>
    <li>Kegiatan pokok: menutup keputusan dengan tanggal dan pemberi persetujuannya</li>
    <li>Data kunci: tanggal serta pemberi persetujuan, kemudahan pasang dan ganti, tanggal serta pemberi persetujuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus untuk dipakai pada bab berikutnya, "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengaruh Penambahan Massa Lokal terhadap Pergeseran Frekuensi Modus: Keputusan Desain Akhir dan Alasan Teknisnya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui normalisasi Bentuk Modus dan Arti Skala Vektor Eigen; Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen; Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen; Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok normalisasi Bentuk Modus tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk normalisasi Bentuk Modus</li>
    <li>Pokok arti Skala Vektor Eigen pada subbab ini</li>
    <li>Kegiatan pokok: menginventarisasi satuan tertukar dan baris tabel bergeser</li>
    <li>Data kunci: jejak kesalahan pada angka lain, diameter dalam dan luar tertukar, arah beban terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — normalisasi Bentuk Modus; arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang normalisasi Bentuk Modus dan Arti Skala Vektor Eigen yang memuat normalisasi Bentuk Modus: diketahui dan ditanyakan ditulis lebih dulu, pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) diterapkan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada normalisasi Bentuk Modus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini normalisasi Bentuk Modus dan Arti Skala Vektor Eigen hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel meletakkan bekal bagi seluruh rangkaian normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Ke depan, hasilnya diteruskan ke "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai normalisasi Bentuk Modus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk normalisasi Bentuk Modus</li>
    <li>Pokok arti Skala Vektor Eigen pada subbab ini</li>
    <li>Kegiatan pokok: mengacu pada kriteria penentu hasil perhitungan</li>
    <li>Data kunci: angka terpilih untuk gambar kerja, margin keamanan terpilih, penentu akhir suku cadang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Getaran Mekanik — isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — normalisasi Bentuk Modus; arti Skala Vektor Eigen: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi normalisasi Bentuk Modus dan Arti Skala Vektor Eigen diambil kasus yang memuat normalisasi Bentuk Modus, lalu normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data normalisasi Bentuk Modus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada keputusan desain akhir untuk normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan normalisasi Bentuk Modus dan Arti Skala Vektor Eigen dengan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai normalisasi Bentuk Modus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk normalisasi Bentuk Modus</li>
    <li>Pokok arti Skala Vektor Eigen pada subbab ini</li>
    <li>Kegiatan pokok: membetulkan lambang yang tertukar sebelum hitungan dimulai</li>
    <li>Data kunci: modul atau diametral pitch, tegangan izin (MPa), diameter nominal (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — normalisasi Bentuk Modus; arti Skala Vektor Eigen: Notasi; simbol — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang normalisasi Bentuk Modus dan Arti Skala Vektor Eigen yang memuat normalisasi Bentuk Modus: diketahui dan ditanyakan ditulis lebih dulu, pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF diterapkan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada normalisasi Bentuk Modus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Pada akhir subbab, pembaca sanggup membedakan normalisasi Bentuk Modus dari arti Skala Vektor Eigen: Persamaan Kerja dan memilih pendekatan yang tepat untuk masing-masing di dalam normalisasi Bentuk Modus dan Arti Skala Vektor Eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk normalisasi Bentuk Modus</li>
    <li>Pokok arti Skala Vektor Eigen pada subbab ini</li>
    <li>Kegiatan pokok: mencatat asumsi beban, tumpuan, dan material pendampingnya</li>
    <li>Data kunci: pengaruh beban kejut, asumsi beban statis ekivalen, distribusi beban tidak merata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Getaran Mekanik — isolasi mulai efektif di atas akar 2 kali fn. Pembaca dikenalkan pada kosakata pokoknya — normalisasi Bentuk Modus; arti Skala Vektor Eigen: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di normalisasi Bentuk Modus dan Arti Skala Vektor Eigen, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi normalisasi Bentuk Modus dan Arti Skala Vektor Eigen diambil kasus yang memuat normalisasi Bentuk Modus, lalu normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data normalisasi Bentuk Modus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan normalisasi Bentuk Modus dan Arti Skala Vektor Eigen dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai normalisasi Bentuk Modus — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk normalisasi Bentuk Modus</li>
    <li>Pokok arti Skala Vektor Eigen pada subbab ini</li>
    <li>Kegiatan pokok: menulis urutan hitung agar dapat diulang perancang lain</li>
    <li>Data kunci: pembulatan ukuran ke standar, pemeriksaan defleksi atau kekakuan, pemeriksaan tegangan yang terjadi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Unsur istilah yang menyusunnya (normalisasi Bentuk Modus; arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang normalisasi Bentuk Modus dan Arti Skala Vektor Eigen yang memuat normalisasi Bentuk Modus: diketahui dan ditanyakan ditulis lebih dulu, pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) diterapkan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada normalisasi Bentuk Modus diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini normalisasi Bentuk Modus dan Arti Skala Vektor Eigen hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian normalisasi Bentuk Modus dan Arti Skala Vektor Eigen. Pada akhir subbab, pembaca sanggup membedakan normalisasi Bentuk Modus dari arti Skala Vektor Eigen: Pembacaan Tabel dan memilih pendekatan yang tepat untuk masing-masing di dalam normalisasi Bentuk Modus dan Arti Skala Vektor Eigen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk normalisasi Bentuk Modus</li>
    <li>Pokok arti Skala Vektor Eigen pada subbab ini</li>
    <li>Kegiatan pokok: membaca skala logaritmik memakai perbandingan nilai</li>
    <li>Data kunci: satuan kepala kolom, interpolasi antarbaris, interpolasi antarbaris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Getaran Mekanik — rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Pembaca dikenalkan pada kosakata pokoknya — normalisasi Bentuk Modus; arti Skala Vektor Eigen: Pembacaan Tabel; grafik Standar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di normalisasi Bentuk Modus dan Arti Skala Vektor Eigen, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi normalisasi Bentuk Modus dan Arti Skala Vektor Eigen diambil kasus yang memuat normalisasi Bentuk Modus, lalu normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data normalisasi Bentuk Modus dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini normalisasi Bentuk Modus dan Arti Skala Vektor Eigen hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, normalisasi Bentuk Modus dan Arti Skala Vektor Eigen: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal normalisasi Bentuk Modus dan Arti Skala Vektor Eigen untuk dipakai pada bab berikutnya, "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan normalisasi Bentuk Modus dan Arti Skala Vektor Eigen dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan; Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan; Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan; Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kopling Massa melalui Fluida tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk kopling Massa melalui Fluida</li>
    <li>Pokok struktur Bersama Sekilas Pemodelan pada subbab ini</li>
    <li>Kegiatan pokok: menjelaskan makna fisik perubahan tanda hasil persamaan</li>
    <li>Data kunci: rentang putaran operasi, kondisi tumpuan ujung, beban kerja terukur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Istilah penyusunnya — kopling Massa melalui Fluida; struktur Bersama Sekilas Pemodelan: Persamaan Kerja; asumsi Pemakaiannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kopling Massa melalui Fluida dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kopling Massa melalui Fluida yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya meletakkan bekal bagi seluruh rangkaian kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Ke depan, hasilnya diteruskan ke "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kopling Massa melalui Fluida — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk kopling Massa melalui Fluida</li>
    <li>Pokok struktur Bersama Sekilas Pemodelan pada subbab ini</li>
    <li>Kegiatan pokok: menutup hitungan dengan ukuran terpilih siap gambar kerja</li>
    <li>Data kunci: pemeriksaan defleksi atau kekakuan, data beban dan putaran, pemeriksaan defleksi atau kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (kopling Massa melalui Fluida; struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan yang memuat kopling Massa melalui Fluida: diketahui dan ditanyakan ditulis lebih dulu, pakem derajat kebebasan = jumlah koordinat bebas penentu gerak diterapkan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kopling Massa melalui Fluida diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kopling Massa melalui Fluida — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk kopling Massa melalui Fluida</li>
    <li>Pokok struktur Bersama Sekilas Pemodelan pada subbab ini</li>
    <li>Kegiatan pokok: memilih baris tabel dari perpotongan dua besaran penentu</li>
    <li>Data kunci: nomor tabel dan edisi standar, satuan kepala kolom, kolom putaran atau ukuran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Istilah penyusunnya — kopling Massa melalui Fluida; struktur Bersama Sekilas Pemodelan: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan yang memuat kopling Massa melalui Fluida: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kopling Massa melalui Fluida diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kopling Massa melalui Fluida — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk kopling Massa melalui Fluida</li>
    <li>Pokok struktur Bersama Sekilas Pemodelan pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa beban puncak dan beban normal secara terpisah</li>
    <li>Data kunci: kriteria kekakuan, pencatatan angka penentu, batas defleksi fungsional</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — kopling Massa melalui Fluida; struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya diringkas oleh pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kopling Massa melalui Fluida dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kopling Massa melalui Fluida yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kopling Massa melalui Fluida dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk kopling Massa melalui Fluida</li>
    <li>Pokok struktur Bersama Sekilas Pemodelan pada subbab ini</li>
    <li>Kegiatan pokok: menandai kegagalan berulang sebagai penyebab sistemik</li>
    <li>Data kunci: jadwal pemeriksaan berkala, keausan berlebih, deformasi permanen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (kopling Massa melalui Fluida; struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kopling Massa melalui Fluida dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kopling Massa melalui Fluida yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada mode gagal yang dicegah untuk kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kopling Massa melalui Fluida — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk kopling Massa melalui Fluida</li>
    <li>Pokok struktur Bersama Sekilas Pemodelan pada subbab ini</li>
    <li>Kegiatan pokok: menggugurkan kandidat yang ruang pasangnya tidak terpenuhi</li>
    <li>Data kunci: batas putaran katalog, ukuran pasang dan suaian, ukuran pasang dan suaian</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — kopling Massa melalui Fluida; struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan diambil kasus yang memuat kopling Massa melalui Fluida, lalu kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kopling Massa melalui Fluida dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan hanya dibahas dari sisi pemilihan dari katalog pabrikan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kopling Massa melalui Fluida dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk kopling Massa melalui Fluida</li>
    <li>Pokok struktur Bersama Sekilas Pemodelan pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan toleransi selisih sebelum membandingkan dua hasil</li>
    <li>Data kunci: pemeriksaan orde besaran, keputusan terima atau hitung ulang, sumber selisih utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — kopling Massa melalui Fluida; struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan yang memuat kopling Massa melalui Fluida: diketahui dan ditanyakan ditulis lebih dulu, pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF diterapkan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kopling Massa melalui Fluida diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan untuk dipakai pada bab berikutnya, "Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kopling Massa melalui Fluida dan Struktur Bersama Sekilas Pemodelan: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas; Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas; Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas; Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sistem Tiga Massa Berjajar untuk Poros dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk sistem Tiga Massa Berjajar untuk Poros</li>
    <li>Pokok dua Mesin yang Terhubung Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: memilih faktor keamanan dari ketidakpastian beban dan material</li>
    <li>Data kunci: tegangan kerja terbesar, syarat diterima atau ditolak, tegangan kerja terbesar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — sistem Tiga Massa Berjajar untuk Poros; dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas diambil kasus yang memuat sistem Tiga Massa Berjajar untuk Poros, lalu sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem Tiga Massa Berjajar untuk Poros dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman dan Faktor Keamanannya meletakkan bekal bagi seluruh rangkaian sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Ke depan, hasilnya diteruskan ke "Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sistem Tiga Massa Berjajar untuk Poros dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk sistem Tiga Massa Berjajar untuk Poros</li>
    <li>Pokok dua Mesin yang Terhubung Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: mengurutkan penyebab lapangan dari yang termudah diperiksa</li>
    <li>Data kunci: bunyi tidak normal, perubahan warna permukaan, bunyi tidak normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — sistem Tiga Massa Berjajar untuk Poros; dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas yang memuat sistem Tiga Massa Berjajar untuk Poros: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem Tiga Massa Berjajar untuk Poros diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada mode gagal yang dicegah untuk sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sistem Tiga Massa Berjajar untuk Poros dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk sistem Tiga Massa Berjajar untuk Poros</li>
    <li>Pokok dua Mesin yang Terhubung Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: menandai baris katalog beserta kapasitas dan batas putarannya</li>
    <li>Data kunci: syarat pelumasan awal, ukuran pasang dan suaian, syarat pelumasan awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — sistem Tiga Massa Berjajar untuk Poros; dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas diambil kasus yang memuat sistem Tiga Massa Berjajar untuk Poros, lalu sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem Tiga Massa Berjajar untuk Poros dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas dengan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Pada akhir subbab, pembaca sanggup membedakan sistem Tiga Massa Berjajar untuk Poros dari dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan dan memilih pendekatan yang tepat untuk masing-masing di dalam sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk sistem Tiga Massa Berjajar untuk Poros</li>
    <li>Pokok dua Mesin yang Terhubung Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: memperkirakan orde besaran dari hubungan paling kasar</li>
    <li>Data kunci: catatan pada lembar hitung, catatan pada lembar hitung, rumus perkiraan kasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — sistem Tiga Massa Berjajar untuk Poros; dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas yang memuat sistem Tiga Massa Berjajar untuk Poros: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sistem Tiga Massa Berjajar untuk Poros diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sistem Tiga Massa Berjajar untuk Poros dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk sistem Tiga Massa Berjajar untuk Poros</li>
    <li>Pokok dua Mesin yang Terhubung Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: menempatkan deteksi dini sebelum tahap perakitan dimulai</li>
    <li>Data kunci: arah beban terbalik, arah beban terbalik, baris tabel bergeser</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — sistem Tiga Massa Berjajar untuk Poros; dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas diambil kasus yang memuat sistem Tiga Massa Berjajar untuk Poros, lalu sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sistem Tiga Massa Berjajar untuk Poros dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas untuk dipakai pada bab berikutnya, "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sistem Tiga Massa Berjajar untuk Poros dan Dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, kekeliruan khas pembaca adalah tertukar antara sistem Tiga Massa Berjajar untuk Poros dan dua Mesin yang Terhubung Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Lebih dari Satu Derajat Kebebasan: Sistem MDOF dan Matriks Massa–Kekakuan" (rumpun Getaran Mekanik). Isi bab bergerak melalui batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan; Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan; Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan; Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sistem banyak derajat kebebasan dan matriks massa kekakuan sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan</li>
    <li>Kegiatan pokok: memburu sumber selisih dari satuan dan kondisi batas</li>
    <li>Data kunci: pembanding dua kriteria, data ukur lapangan, toleransi selisih persen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan hanya dibahas dari sisi pemeriksaan silang hitungan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan meletakkan bekal bagi seluruh rangkaian batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Ke depan, hasilnya diteruskan ke "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan</li>
    <li>Kegiatan pokok: menginventarisasi satuan tertukar dan baris tabel bergeser</li>
    <li>Data kunci: diameter dalam dan luar tertukar, jejak kesalahan pada angka lain, baris tabel bergeser</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan diambil kasus yang memuat batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, kekeliruan khas pembaca adalah tertukar antara batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan</li>
    <li>Kegiatan pokok: menulis kandidat gugur beserta angka penyebab gugurnya</li>
    <li>Data kunci: syarat pembatal keputusan, kemudahan pasang dan ganti, margin keamanan terpilih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan yang memuat batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan</li>
    <li>Kegiatan pokok: menyelaraskan lambang pada gambar dan lembar hitung</li>
    <li>Data kunci: kekasaran permukaan Ra (µm), lebar muka (mm), diameter nominal (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi; simbol; dan Satuannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan yang memuat batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan</li>
    <li>Kegiatan pokok: memeriksa dimensi tiap suku sebelum angka dimasukkan</li>
    <li>Data kunci: batas tegangan izin, kondisi tumpuan ujung, beban kerja terukur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan diambil kasus yang memuat batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja, lalu batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan hanya dibahas dari sisi persamaan kerja dan asumsinya. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya, kekeliruan khas pembaca adalah tertukar antara batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan asumsi Pemakaiannya, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan</li>
    <li>Kegiatan pokok: menyusun langkah dari masukan menuju keluaran</li>
    <li>Data kunci: margin terhadap batas izin, pembulatan ukuran ke standar, pemilihan ukuran awal dari tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke analisis modal lengkap dan pengujiannya (milik Buku 31 (Konstruksi dan Perancangan Mekanikal)), serta tidak membahas FEA — analisis modal berbasis FEA disebut sebagai alat pembanding, mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Getaran Mekanik. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas Jumlah Derajat Kebebasan yang Layak untuk Hitungan Tangan. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>
