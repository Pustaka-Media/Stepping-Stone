<h1>Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu</h1>

<h2>Daftar Bab Buku 32</h2>

<p><strong>Batas Cakupan:</strong> Persamaan gelombang batang, tali, balok, dan poros; solusi eksak untuk string dan balok dengan tumpuan simply supported, cantilever, dan fixed–free; pengaruh massa tersebar versus massa termampat (lumped); metode Rayleigh untuk estimasi frekuensi alami; mode getar sistem kontinu pengantar. Model terpusat (Jeffcott) dan pemeriksaan kecepatan kritis lateral poros dengan bantalan dibahas di Buku 29 (Konstruksi dan Perancangan Mekanikal). TIDAK membahas teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)).</p>

<details>
<summary><h2>Bab 1: Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya; Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya; Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya; Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai persamaan Gelombang Batang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk persamaan Gelombang Batang</li>
    <li>Pokok tali serta Kecepatan Rambat Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: mengumpulkan dan memeriksa kelengkapan data awal</li>
    <li>Data kunci: pemeriksaan tegangan yang terjadi, ukuran akhir siap gambar, pemeriksaan defleksi atau kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — persamaan Gelombang Batang; tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus persamaan Gelombang Batang dari awal sampai akhir: rumusan soal, penerapan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data persamaan Gelombang Batang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah meletakkan bekal bagi seluruh rangkaian persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Ke depan, hasilnya diteruskan ke "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok persamaan Gelombang Batang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk persamaan Gelombang Batang</li>
    <li>Pokok tali serta Kecepatan Rambat Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: membulatkan hasil bacaan ke arah yang aman</li>
    <li>Data kunci: kolom putaran atau ukuran, kurva faktor koreksi, baris beban terdekat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Istilah penyusunnya — persamaan Gelombang Batang; tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus persamaan Gelombang Batang dari awal sampai akhir: rumusan soal, penerapan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data persamaan Gelombang Batang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok persamaan Gelombang Batang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk persamaan Gelombang Batang</li>
    <li>Pokok tali serta Kecepatan Rambat Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan batas pengendali sebagai angka yang tegas</li>
    <li>Data kunci: faktor keamanan beban tak pasti, tegangan luluh material, tegangan kerja terbesar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — persamaan Gelombang Batang; tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman; faktor Keamanannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: isolasi mulai efektif di atas akar 2 kali fn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya diambil kasus yang memuat persamaan Gelombang Batang, lalu persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data persamaan Gelombang Batang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya dengan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai persamaan Gelombang Batang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk persamaan Gelombang Batang</li>
    <li>Pokok tali serta Kecepatan Rambat Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: menjadwalkan pemeriksaan sebelum tanda awal muncul</li>
    <li>Data kunci: keausan berlebih, umur pakai tersisa, pola kegagalan tipikal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Getaran Mekanik — rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Pembaca dikenalkan pada kosakata pokoknya — persamaan Gelombang Batang; tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya diambil kasus yang memuat persamaan Gelombang Batang, lalu persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data persamaan Gelombang Batang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada mode gagal yang dicegah untuk persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok persamaan Gelombang Batang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk persamaan Gelombang Batang</li>
    <li>Pokok tali serta Kecepatan Rambat Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: menandai baris katalog beserta kapasitas dan batas putarannya</li>
    <li>Data kunci: alasan kandidat gugur, syarat pelumasan awal, kelas toleransi komponen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — persamaan Gelombang Batang; tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya yang memuat persamaan Gelombang Batang: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada persamaan Gelombang Batang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya hanya dibahas dari sisi pemilihan dari katalog pabrikan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Pada akhir subbab, pembaca sanggup membedakan persamaan Gelombang Batang dari tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan dan memilih pendekatan yang tepat untuk masing-masing di dalam persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk persamaan Gelombang Batang</li>
    <li>Pokok tali serta Kecepatan Rambat Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: menahan hasil yang menyimpang jauh dari perkiraan kasar</li>
    <li>Data kunci: keputusan terima atau hitung ulang, nama pemeriksa dan tanggal, data ukur lapangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — persamaan Gelombang Batang; tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya yang memuat persamaan Gelombang Batang: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada persamaan Gelombang Batang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai persamaan Gelombang Batang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk persamaan Gelombang Batang</li>
    <li>Pokok tali serta Kecepatan Rambat Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: menempatkan deteksi dini sebelum tahap perakitan dimulai</li>
    <li>Data kunci: koreksi setempat yang sah, baris tabel bergeser, tanda tegangan terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (persamaan Gelombang Batang; tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel bertumpu pada pakem kelompok ini: isolasi mulai efektif di atas akar 2 kali fn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya diambil kasus yang memuat persamaan Gelombang Batang, lalu persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data persamaan Gelombang Batang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya untuk dipakai pada bab berikutnya, "Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada persamaan Gelombang Batang dan Tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, kekeliruan khas pembaca adalah tertukar antara persamaan Gelombang Batang dan tali serta Kecepatan Rambat Gelombangnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit; Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit; Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit; Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit. Pada akhir subbab, pembaca sanggup membedakan getaran Longitudinal Batang dengan Ujung Bebas dari ujung Jepit: Mode Gagal yang Harus Dicegah dan memilih pendekatan yang tepat untuk masing-masing di dalam getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk getaran Longitudinal Batang dengan Ujung Bebas</li>
    <li>Pokok ujung Jepit pada subbab ini</li>
    <li>Kegiatan pokok: melampirkan pola kegagalan tipikal untuk pengenalan lapangan</li>
    <li>Data kunci: pola kegagalan tipikal, jadwal pemeriksaan berkala, jadwal pemeriksaan berkala</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — getaran Longitudinal Batang dengan Ujung Bebas; ujung Jepit: Mode Gagal yang Harus Dicegah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit diambil kasus yang memuat getaran Longitudinal Batang dengan Ujung Bebas, lalu getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data getaran Longitudinal Batang dengan Ujung Bebas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Mode Gagal yang Harus Dicegah meletakkan bekal bagi seluruh rangkaian getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit. Ke depan, hasilnya diteruskan ke "Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai getaran Longitudinal Batang dengan Ujung Bebas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk getaran Longitudinal Batang dengan Ujung Bebas</li>
    <li>Pokok ujung Jepit pada subbab ini</li>
    <li>Kegiatan pokok: menandai baris katalog beserta kapasitas dan batas putarannya</li>
    <li>Data kunci: syarat pelumasan awal, kode seri katalog, alasan kandidat gugur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (getaran Longitudinal Batang dengan Ujung Bebas; ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit yang memuat getaran Longitudinal Batang dengan Ujung Bebas: diketahui dan ditanyakan ditulis lebih dulu, pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF diterapkan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Longitudinal Batang dengan Ujung Bebas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai getaran Longitudinal Batang dengan Ujung Bebas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk getaran Longitudinal Batang dengan Ujung Bebas</li>
    <li>Pokok ujung Jepit pada subbab ini</li>
    <li>Kegiatan pokok: memburu sumber selisih dari satuan dan kondisi batas</li>
    <li>Data kunci: rumus perkiraan kasar, sumber selisih utama, rumus perkiraan kasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — getaran Longitudinal Batang dengan Ujung Bebas; ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit yang memuat getaran Longitudinal Batang dengan Ujung Bebas: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Longitudinal Batang dengan Ujung Bebas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai getaran Longitudinal Batang dengan Ujung Bebas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk getaran Longitudinal Batang dengan Ujung Bebas</li>
    <li>Pokok ujung Jepit pada subbab ini</li>
    <li>Kegiatan pokok: merekam penyebab kesalahan berulang untuk pelatihan berikutnya</li>
    <li>Data kunci: jejak kesalahan pada angka lain, pemeriksaan sebelum rakit, tanda tegangan terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — getaran Longitudinal Batang dengan Ujung Bebas; ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel bertumpu pada pakem kelompok ini: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit diambil kasus yang memuat getaran Longitudinal Batang dengan Ujung Bebas, lalu getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data getaran Longitudinal Batang dengan Ujung Bebas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, kekeliruan khas pembaca adalah tertukar antara getaran Longitudinal Batang dengan Ujung Bebas dan ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit. Pada akhir subbab, pembaca sanggup membedakan getaran Longitudinal Batang dengan Ujung Bebas dari ujung Jepit: Keputusan Desain Akhir dan memilih pendekatan yang tepat untuk masing-masing di dalam getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk getaran Longitudinal Batang dengan Ujung Bebas</li>
    <li>Pokok ujung Jepit pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan angka terpilih beserta syarat pembatalnya</li>
    <li>Data kunci: margin keamanan terpilih, biaya dan ketersediaan, kemudahan pasang dan ganti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Keputusan Desain Akhir dan Alasan Teknisnya, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — getaran Longitudinal Batang dengan Ujung Bebas; ujung Jepit: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Keputusan Desain Akhir dan Alasan Teknisnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Keputusan Desain Akhir dan Alasan Teknisnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit yang memuat getaran Longitudinal Batang dengan Ujung Bebas: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Keputusan Desain Akhir dan Alasan Teknisnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Longitudinal Batang dengan Ujung Bebas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Keputusan Desain Akhir dan Alasan Teknisnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal getaran Longitudinal Batang dengan Ujung Bebas dan Ujung Jepit untuk dipakai pada bab berikutnya, "Getaran Torsional Poros Kontinu dan Modusnya". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Getaran Torsional Poros Kontinu dan Modusnya</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui getaran Torsional Poros Kontinu dan Modusnya; Getaran Torsional Poros Kontinu dan Modusnya; Getaran Torsional Poros Kontinu dan Modusnya; Getaran Torsional Poros Kontinu dan Modusnya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Getaran Torsional Poros Kontinu dan Modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Torsional Poros Kontinu dan Modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian getaran Torsional Poros Kontinu dan Modusnya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai getaran Torsional Poros Kontinu — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk getaran Torsional Poros Kontinu</li>
    <li>Pokok modusnya pada subbab ini</li>
    <li>Kegiatan pokok: membesarkan akibat kesalahan terhadap margin yang tersedia</li>
    <li>Data kunci: diameter dalam dan luar tertukar, satuan tertukar, baris tabel bergeser</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: getaran Torsional Poros Kontinu dan Modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — getaran Torsional Poros Kontinu; modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Torsional Poros Kontinu dan Modusnya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada getaran Torsional Poros Kontinu dan Modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal getaran Torsional Poros Kontinu dan Modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi getaran Torsional Poros Kontinu dan Modusnya diambil kasus yang memuat getaran Torsional Poros Kontinu, lalu getaran Torsional Poros Kontinu dan Modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data getaran Torsional Poros Kontinu dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga getaran Torsional Poros Kontinu dan Modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk getaran Torsional Poros Kontinu dan Modusnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, getaran Torsional Poros Kontinu dan Modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel meletakkan bekal bagi seluruh rangkaian getaran Torsional Poros Kontinu dan Modusnya. Ke depan, hasilnya diteruskan ke "Getaran Torsional Poros Kontinu dan Modusnya: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan getaran Torsional Poros Kontinu dan Modusnya dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada getaran Torsional Poros Kontinu dan Modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, kekeliruan khas pembaca adalah tertukar antara getaran Torsional Poros Kontinu dan modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Getaran Torsional Poros Kontinu dan Modusnya: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Torsional Poros Kontinu dan Modusnya: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian getaran Torsional Poros Kontinu dan Modusnya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok getaran Torsional Poros Kontinu tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk getaran Torsional Poros Kontinu</li>
    <li>Pokok modusnya pada subbab ini</li>
    <li>Kegiatan pokok: mengacu pada kriteria penentu hasil perhitungan</li>
    <li>Data kunci: penentu akhir suku cadang, syarat pembatal keputusan, margin keamanan terpilih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Torsional Poros Kontinu dan Modusnya: Keputusan Desain Akhir dan Alasan Teknisnya, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Istilah penyusunnya — getaran Torsional Poros Kontinu; modusnya: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam getaran Torsional Poros Kontinu dan Modusnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Torsional Poros Kontinu dan Modusnya: Keputusan Desain Akhir dan Alasan Teknisnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Torsional Poros Kontinu dan Modusnya: Keputusan Desain Akhir dan Alasan Teknisnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Torsional Poros Kontinu dan Modusnya yang memuat getaran Torsional Poros Kontinu: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada getaran Torsional Poros Kontinu dan Modusnya: Keputusan Desain Akhir dan Alasan Teknisnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Torsional Poros Kontinu diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Torsional Poros Kontinu dan Modusnya: Keputusan Desain Akhir dan Alasan Teknisnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Torsional Poros Kontinu dan Modusnya hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Torsional Poros Kontinu dan Modusnya: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, getaran Torsional Poros Kontinu dan Modusnya: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Torsional Poros Kontinu dan Modusnya: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Getaran Torsional Poros Kontinu dan Modusnya: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Torsional Poros Kontinu dan Modusnya: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian getaran Torsional Poros Kontinu dan Modusnya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil getaran Torsional Poros Kontinu dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk getaran Torsional Poros Kontinu</li>
    <li>Pokok modusnya pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan satuan sudut, putaran, dan torsi secara eksplisit</li>
    <li>Data kunci: jari-jari fillet (mm), kekasaran permukaan Ra (µm), jari-jari fillet (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: getaran Torsional Poros Kontinu dan Modusnya: Notasi, Simbol, dan Satuannya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — getaran Torsional Poros Kontinu; modusnya: Notasi; simbol — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam getaran Torsional Poros Kontinu dan Modusnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada getaran Torsional Poros Kontinu dan Modusnya: Notasi, Simbol, dan Satuannya bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal getaran Torsional Poros Kontinu dan Modusnya: Notasi, Simbol, dan Satuannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi getaran Torsional Poros Kontinu dan Modusnya diambil kasus yang memuat getaran Torsional Poros Kontinu, lalu getaran Torsional Poros Kontinu dan Modusnya: Notasi, Simbol, dan Satuannya dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data getaran Torsional Poros Kontinu dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga getaran Torsional Poros Kontinu dan Modusnya: Notasi, Simbol, dan Satuannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada getaran Torsional Poros Kontinu dan Modusnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Torsional Poros Kontinu dan Modusnya: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, getaran Torsional Poros Kontinu dan Modusnya: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan getaran Torsional Poros Kontinu dan Modusnya dengan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian getaran Torsional Poros Kontinu dan Modusnya. Pada akhir subbab, pembaca sanggup membedakan getaran Torsional Poros Kontinu dari modusnya: Persamaan Kerja dan memilih pendekatan yang tepat untuk masing-masing di dalam getaran Torsional Poros Kontinu dan Modusnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk getaran Torsional Poros Kontinu</li>
    <li>Pokok modusnya pada subbab ini</li>
    <li>Kegiatan pokok: mencatat asumsi beban, tumpuan, dan material pendampingnya</li>
    <li>Data kunci: rentang putaran operasi, batas tegangan izin, distribusi beban tidak merata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (getaran Torsional Poros Kontinu; modusnya: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada getaran Torsional Poros Kontinu dan Modusnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus getaran Torsional Poros Kontinu dari awal sampai akhir: rumusan soal, penerapan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% pada getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data getaran Torsional Poros Kontinu yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada getaran Torsional Poros Kontinu dan Modusnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Torsional Poros Kontinu dan Modusnya: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian getaran Torsional Poros Kontinu dan Modusnya. Pada akhir subbab, pembaca sanggup membedakan getaran Torsional Poros Kontinu dari modusnya: Prosedur Hitung Langkah demi Langkah dan memilih pendekatan yang tepat untuk masing-masing di dalam getaran Torsional Poros Kontinu dan Modusnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk getaran Torsional Poros Kontinu</li>
    <li>Pokok modusnya pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan angka akhir beserta margin terhadap batasnya</li>
    <li>Data kunci: pemeriksaan defleksi atau kekakuan, pemeriksaan satuan tiap langkah, pembulatan ukuran ke standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Pembaca dikenalkan pada kosakata pokoknya — getaran Torsional Poros Kontinu; modusnya: Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Torsional Poros Kontinu dan Modusnya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Torsional Poros Kontinu dan Modusnya yang memuat getaran Torsional Poros Kontinu: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Torsional Poros Kontinu diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada prosedur hitung bertahap untuk getaran Torsional Poros Kontinu dan Modusnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Torsional Poros Kontinu dan Modusnya: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Torsional Poros Kontinu dan Modusnya: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Getaran Torsional Poros Kontinu dan Modusnya: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Torsional Poros Kontinu dan Modusnya: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian getaran Torsional Poros Kontinu dan Modusnya. Pada akhir subbab, pembaca sanggup membedakan getaran Torsional Poros Kontinu dari modusnya: Pembacaan Tabel dan memilih pendekatan yang tepat untuk masing-masing di dalam getaran Torsional Poros Kontinu dan Modusnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk getaran Torsional Poros Kontinu</li>
    <li>Pokok modusnya pada subbab ini</li>
    <li>Kegiatan pokok: meminta pembacaan ulang oleh pemeriksa kedua</li>
    <li>Data kunci: interpolasi antarbaris, nomor tabel dan edisi standar, nomor tabel dan edisi standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Torsional Poros Kontinu dan Modusnya: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Istilah penyusunnya — getaran Torsional Poros Kontinu; modusnya: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam getaran Torsional Poros Kontinu dan Modusnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Torsional Poros Kontinu dan Modusnya: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Torsional Poros Kontinu dan Modusnya: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Torsional Poros Kontinu dan Modusnya yang memuat getaran Torsional Poros Kontinu: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada getaran Torsional Poros Kontinu dan Modusnya: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Torsional Poros Kontinu diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Torsional Poros Kontinu dan Modusnya: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk getaran Torsional Poros Kontinu dan Modusnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Torsional Poros Kontinu dan Modusnya: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, getaran Torsional Poros Kontinu dan Modusnya: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal getaran Torsional Poros Kontinu dan Modusnya untuk dipakai pada bab berikutnya, "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu; Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu; Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu; Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu</li>
    <li>Kegiatan pokok: mencatat nomor persamaan rujukan pada buku pegangan</li>
    <li>Data kunci: distribusi beban tidak merata, faktor beban aplikasi, asumsi beban statis ekivalen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya meletakkan bekal bagi seluruh rangkaian persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Ke depan, hasilnya diteruskan ke "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu</li>
    <li>Kegiatan pokok: menulis urutan hitung agar dapat diulang perancang lain</li>
    <li>Data kunci: data beban dan putaran, pemilihan ukuran awal dari tabel, data beban dan putaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Unsur istilah yang menyusunnya (persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada prosedur hitung bertahap untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu</li>
    <li>Kegiatan pokok: mencantumkan edisi standar dan nomor tabel yang dipakai</li>
    <li>Data kunci: satuan kepala kolom, interpolasi antarbaris, daerah larangan ekstrapolasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu diambil kasus yang memuat persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel, lalu persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu</li>
    <li>Kegiatan pokok: mencatat penolakan beserta angka pelanggarannya</li>
    <li>Data kunci: tegangan luluh material, tegangan luluh material, kriteria kekakuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya diringkas oleh pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu</li>
    <li>Kegiatan pokok: memilih perubahan desain pencegah yang paling menurunkan risiko</li>
    <li>Data kunci: pola kegagalan tipikal, bunyi tidak normal, deformasi permanen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu diambil kasus yang memuat persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah, lalu persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu dengan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu</li>
    <li>Kegiatan pokok: membandingkan alternatif merek pada kapasitas dan ukuran pasang</li>
    <li>Data kunci: kapasitas beban dinamis, ketersediaan suku cadang, alasan kandidat gugur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu diambil kasus yang memuat persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan, lalu persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu hanya dibahas dari sisi pemilihan dari katalog pabrikan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu</li>
    <li>Kegiatan pokok: memperkirakan orde besaran dari hubungan paling kasar</li>
    <li>Data kunci: data ukur lapangan, pemeriksaan orde besaran, sumber selisih utama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu hanya dibahas dari sisi pemeriksaan silang hitungan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu untuk dipakai pada bab berikutnya, "Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported)". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam persamaan Balok Euler-Bernoulli untuk Getaran Lentur Kontinu. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui frekuensi Alami Balok Tumpuan Sederhana (Simply Supported); Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported); Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported); Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Pada akhir subbab, pembaca sanggup membedakan frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dari faktor Keamanannya dan memilih pendekatan yang tepat untuk masing-masing di dalam frekuensi Alami Balok Tumpuan Sederhana (Simply Supported).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk frekuensi Alami Balok Tumpuan Sederhana (Simply Supported)</li>
    <li>Kegiatan pokok: menerima hasil dari kriteria yang paling mengendalikan</li>
    <li>Data kunci: tegangan luluh material, batas suhu operasi, tegangan luluh material</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dan Faktor Keamanannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dan Faktor Keamanannya diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dan Faktor Keamanannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dan Faktor Keamanannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dan Faktor Keamanannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini frekuensi Alami Balok Tumpuan Sederhana (Simply Supported) hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dan Faktor Keamanannya meletakkan bekal bagi seluruh rangkaian frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Ke depan, hasilnya diteruskan ke "Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dan Faktor Keamanannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk frekuensi Alami Balok Tumpuan Sederhana (Simply Supported)</li>
    <li>Kegiatan pokok: memetakan tanda awal kerusakan yang dapat diamati</li>
    <li>Data kunci: pitting atau skor, retak permukaan, jadwal pemeriksaan berkala</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di frekuensi Alami Balok Tumpuan Sederhana (Simply Supported), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini frekuensi Alami Balok Tumpuan Sederhana (Simply Supported) hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk frekuensi Alami Balok Tumpuan Sederhana (Simply Supported)</li>
    <li>Kegiatan pokok: membandingkan alternatif merek pada kapasitas dan ukuran pasang</li>
    <li>Data kunci: ukuran pasang dan suaian, alasan kandidat gugur, perkakas pemasangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi Alami Balok Tumpuan Sederhana (Simply Supported) diambil kasus yang memuat frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan, lalu frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan frekuensi Alami Balok Tumpuan Sederhana (Simply Supported) dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk frekuensi Alami Balok Tumpuan Sederhana (Simply Supported)</li>
    <li>Kegiatan pokok: menghitung pembanding dari rumus paling sederhana yang tersedia</li>
    <li>Data kunci: nama pemeriksa dan tanggal, pemeriksaan orde besaran, nama pemeriksa dan tanggal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi Alami Balok Tumpuan Sederhana (Simply Supported) diambil kasus yang memuat frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan, lalu frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan frekuensi Alami Balok Tumpuan Sederhana (Simply Supported) dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk frekuensi Alami Balok Tumpuan Sederhana (Simply Supported)</li>
    <li>Kegiatan pokok: menyusun daftar periksa satu halaman sebelum gambar dilepas</li>
    <li>Data kunci: arah beban terbalik, pemeriksaan sebelum rakit, arah beban terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di frekuensi Alami Balok Tumpuan Sederhana (Simply Supported), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah kesalahan penerapan di bengkel pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal frekuensi Alami Balok Tumpuan Sederhana (Simply Supported) untuk dipakai pada bab berikutnya, "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada frekuensi Alami Balok Tumpuan Sederhana (Simply Supported): Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam frekuensi Alami Balok Tumpuan Sederhana (Simply Supported). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui frekuensi Alami Balok Kantilever dan Balok Jepit Bebas; Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas; Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas; Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai frekuensi Alami Balok Kantilever — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk frekuensi Alami Balok Kantilever</li>
    <li>Pokok balok Jepit Bebas pada subbab ini</li>
    <li>Kegiatan pokok: menulis kesimpulan terima, bersyarat, atau hitung ulang</li>
    <li>Data kunci: data ukur lapangan, pembanding dua kriteria, keputusan terima atau hitung ulang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — frekuensi Alami Balok Kantilever; balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus frekuensi Alami Balok Kantilever dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data frekuensi Alami Balok Kantilever yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan meletakkan bekal bagi seluruh rangkaian frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Ke depan, hasilnya diteruskan ke "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok frekuensi Alami Balok Kantilever tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk frekuensi Alami Balok Kantilever</li>
    <li>Pokok balok Jepit Bebas pada subbab ini</li>
    <li>Kegiatan pokok: menyusun daftar periksa satu halaman sebelum gambar dilepas</li>
    <li>Data kunci: pembacaan alat ukur, pembacaan alat ukur, diameter dalam dan luar tertukar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — frekuensi Alami Balok Kantilever; balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi Alami Balok Kantilever dan Balok Jepit Bebas diambil kasus yang memuat frekuensi Alami Balok Kantilever, lalu frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data frekuensi Alami Balok Kantilever dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah kesalahan penerapan di bengkel pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan frekuensi Alami Balok Kantilever dan Balok Jepit Bebas dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, kekeliruan khas pembaca adalah tertukar antara frekuensi Alami Balok Kantilever dan balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Pada akhir subbab, pembaca sanggup membedakan frekuensi Alami Balok Kantilever dari balok Jepit Bebas: Keputusan Desain Akhir dan memilih pendekatan yang tepat untuk masing-masing di dalam frekuensi Alami Balok Kantilever dan Balok Jepit Bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk frekuensi Alami Balok Kantilever</li>
    <li>Pokok balok Jepit Bebas pada subbab ini</li>
    <li>Kegiatan pokok: merekam alasan keputusan untuk revisi berikutnya</li>
    <li>Data kunci: tanggal serta pemberi persetujuan, tanggal serta pemberi persetujuan, rekaman alasan teknis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (frekuensi Alami Balok Kantilever; balok Jepit Bebas: Keputusan Desain Akhir; alasan Teknisnya) diurai lebih dulu, sebab kekeliruan pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi Alami Balok Kantilever dan Balok Jepit Bebas diambil kasus yang memuat frekuensi Alami Balok Kantilever, lalu frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data frekuensi Alami Balok Kantilever dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini frekuensi Alami Balok Kantilever dan Balok Jepit Bebas hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan frekuensi Alami Balok Kantilever dan Balok Jepit Bebas dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Pada akhir subbab, pembaca sanggup membedakan frekuensi Alami Balok Kantilever dari balok Jepit Bebas: Notasi dan memilih pendekatan yang tepat untuk masing-masing di dalam frekuensi Alami Balok Kantilever dan Balok Jepit Bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk frekuensi Alami Balok Kantilever</li>
    <li>Pokok balok Jepit Bebas pada subbab ini</li>
    <li>Kegiatan pokok: membetulkan lambang yang tertukar sebelum hitungan dimulai</li>
    <li>Data kunci: lebar muka (mm), torsi terpasang (N·m), torsi terpasang (N·m)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (frekuensi Alami Balok Kantilever; balok Jepit Bebas: Notasi; simbol) diurai lebih dulu, sebab kekeliruan pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus frekuensi Alami Balok Kantilever dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data frekuensi Alami Balok Kantilever yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada notasi dan satuan untuk frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Pada akhir subbab, pembaca sanggup membedakan frekuensi Alami Balok Kantilever dari balok Jepit Bebas: Persamaan Kerja dan memilih pendekatan yang tepat untuk masing-masing di dalam frekuensi Alami Balok Kantilever dan Balok Jepit Bebas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk frekuensi Alami Balok Kantilever</li>
    <li>Pokok balok Jepit Bebas pada subbab ini</li>
    <li>Kegiatan pokok: mencatat asumsi beban, tumpuan, dan material pendampingnya</li>
    <li>Data kunci: batas tegangan izin, pengaruh beban kejut, kondisi tumpuan ujung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (frekuensi Alami Balok Kantilever; balok Jepit Bebas: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus frekuensi Alami Balok Kantilever dari awal sampai akhir: rumusan soal, penerapan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data frekuensi Alami Balok Kantilever yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai frekuensi Alami Balok Kantilever — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk frekuensi Alami Balok Kantilever</li>
    <li>Pokok balok Jepit Bebas pada subbab ini</li>
    <li>Kegiatan pokok: mengembalikan langkah ke data masukan bila pemeriksaan gagal</li>
    <li>Data kunci: ukuran akhir siap gambar, ukuran akhir siap gambar, pemilihan ukuran awal dari tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Pembaca dikenalkan pada kosakata pokoknya — frekuensi Alami Balok Kantilever; balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di frekuensi Alami Balok Kantilever dan Balok Jepit Bebas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi Alami Balok Kantilever dan Balok Jepit Bebas diambil kasus yang memuat frekuensi Alami Balok Kantilever, lalu frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data frekuensi Alami Balok Kantilever dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal frekuensi Alami Balok Kantilever dan Balok Jepit Bebas untuk dipakai pada bab berikutnya, "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan frekuensi Alami Balok Kantilever dan Balok Jepit Bebas dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada frekuensi Alami Balok Kantilever dan Balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah, kekeliruan khas pembaca adalah tertukar antara frekuensi Alami Balok Kantilever dan balok Jepit Bebas: Prosedur Hitung Langkah demi Langkah, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bentuk Modus Balok Kontinu dan Simpul Gelombangnya</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui bentuk Modus Balok Kontinu dan Simpul Gelombangnya; Bentuk Modus Balok Kontinu dan Simpul Gelombangnya; Bentuk Modus Balok Kontinu dan Simpul Gelombangnya; Bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Pada akhir subbab, pembaca sanggup membedakan bentuk Modus Balok Kontinu dari simpul Gelombangnya: Notasi dan memilih pendekatan yang tepat untuk masing-masing di dalam bentuk Modus Balok Kontinu dan Simpul Gelombangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk bentuk Modus Balok Kontinu</li>
    <li>Pokok simpul Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: menuliskan indeks bawah pembeda nilai poros dan lubang</li>
    <li>Data kunci: putaran poros (rpm), gaya tangensial (N), sudut tekan (derajat)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Unsur istilah yang menyusunnya (bentuk Modus Balok Kontinu; simpul Gelombangnya: Notasi; simbol) diurai lebih dulu, sebab kekeliruan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bentuk Modus Balok Kontinu dan Simpul Gelombangnya yang memuat bentuk Modus Balok Kontinu: diketahui dan ditanyakan ditulis lebih dulu, pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF diterapkan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bentuk Modus Balok Kontinu diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Notasi, Simbol, dan Satuannya meletakkan bekal bagi seluruh rangkaian bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Ke depan, hasilnya diteruskan ke "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Pada akhir subbab, pembaca sanggup membedakan bentuk Modus Balok Kontinu dari simpul Gelombangnya: Persamaan Kerja dan memilih pendekatan yang tepat untuk masing-masing di dalam bentuk Modus Balok Kontinu dan Simpul Gelombangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk bentuk Modus Balok Kontinu</li>
    <li>Pokok simpul Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: menurunkan pemakaian persamaan dari bentuk umumnya</li>
    <li>Data kunci: sifat material pada suhu kerja, asumsi beban statis ekivalen, koefisien gesek permukaan kontak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Istilah penyusunnya — bentuk Modus Balok Kontinu; simpul Gelombangnya: Persamaan Kerja; asumsi Pemakaiannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus bentuk Modus Balok Kontinu dari awal sampai akhir: rumusan soal, penerapan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data bentuk Modus Balok Kontinu yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Pada akhir subbab, pembaca sanggup membedakan bentuk Modus Balok Kontinu dari simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah dan memilih pendekatan yang tepat untuk masing-masing di dalam bentuk Modus Balok Kontinu dan Simpul Gelombangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk bentuk Modus Balok Kontinu</li>
    <li>Pokok simpul Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: menyusun langkah dari masukan menuju keluaran</li>
    <li>Data kunci: pemilihan ukuran awal dari tabel, pembulatan ukuran ke standar, ukuran akhir siap gambar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — bentuk Modus Balok Kontinu; simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bentuk Modus Balok Kontinu dan Simpul Gelombangnya yang memuat bentuk Modus Balok Kontinu: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bentuk Modus Balok Kontinu diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bentuk Modus Balok Kontinu dan Simpul Gelombangnya hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil bentuk Modus Balok Kontinu dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk bentuk Modus Balok Kontinu</li>
    <li>Pokok simpul Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: mencantumkan edisi standar dan nomor tabel yang dipakai</li>
    <li>Data kunci: interpolasi antarbaris, interpolasi antarbaris, pembulatan ke arah aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — bentuk Modus Balok Kontinu; simpul Gelombangnya: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bentuk Modus Balok Kontinu dan Simpul Gelombangnya yang memuat bentuk Modus Balok Kontinu: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada bentuk Modus Balok Kontinu diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Pada akhir subbab, pembaca sanggup membedakan bentuk Modus Balok Kontinu dari simpul Gelombangnya: Kriteria Batas Aman dan memilih pendekatan yang tepat untuk masing-masing di dalam bentuk Modus Balok Kontinu dan Simpul Gelombangnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk bentuk Modus Balok Kontinu</li>
    <li>Pokok simpul Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: mencatat penolakan beserta angka pelanggarannya</li>
    <li>Data kunci: margin terhadap beban puncak, syarat diterima atau ditolak, syarat diterima atau ditolak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (bentuk Modus Balok Kontinu; simpul Gelombangnya: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk Modus Balok Kontinu dan Simpul Gelombangnya diambil kasus yang memuat bentuk Modus Balok Kontinu, lalu bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bentuk Modus Balok Kontinu dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bentuk Modus Balok Kontinu dan Simpul Gelombangnya hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan bentuk Modus Balok Kontinu dan Simpul Gelombangnya dengan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bentuk Modus Balok Kontinu — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk bentuk Modus Balok Kontinu</li>
    <li>Pokok simpul Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: mengurutkan penyebab lapangan dari yang termudah diperiksa</li>
    <li>Data kunci: bunyi tidak normal, pola kegagalan tipikal, perubahan warna permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — bentuk Modus Balok Kontinu; simpul Gelombangnya: Mode Gagal yang Harus Dicegah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk Modus Balok Kontinu dan Simpul Gelombangnya diambil kasus yang memuat bentuk Modus Balok Kontinu, lalu bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bentuk Modus Balok Kontinu dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada mode gagal yang dicegah untuk bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan bentuk Modus Balok Kontinu dan Simpul Gelombangnya dengan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai bentuk Modus Balok Kontinu — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk bentuk Modus Balok Kontinu</li>
    <li>Pokok simpul Gelombangnya pada subbab ini</li>
    <li>Kegiatan pokok: menggugurkan kandidat yang ruang pasangnya tidak terpenuhi</li>
    <li>Data kunci: batas putaran katalog, kode seri katalog, ketersediaan suku cadang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Istilah penyusunnya — bentuk Modus Balok Kontinu; simpul Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bentuk Modus Balok Kontinu dan Simpul Gelombangnya diambil kasus yang memuat bentuk Modus Balok Kontinu, lalu bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data bentuk Modus Balok Kontinu dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk bentuk Modus Balok Kontinu dan Simpul Gelombangnya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, bentuk Modus Balok Kontinu dan Simpul Gelombangnya: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bentuk Modus Balok Kontinu dan Simpul Gelombangnya untuk dipakai pada bab berikutnya, "Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan bentuk Modus Balok Kontinu dan Simpul Gelombangnya dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok; Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok; Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok; Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok</li>
    <li>Kegiatan pokok: membaca kurva tanpa meneruskan keluar rentang datanya</li>
    <li>Data kunci: satuan kepala kolom, kurva faktor koreksi, daerah larangan ekstrapolasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok yang memuat pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel: diketahui dan ditanyakan ditulis lebih dulu, pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) diterapkan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel dan Grafik Standar meletakkan bekal bagi seluruh rangkaian pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok. Ke depan, hasilnya diteruskan ke "Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok. Pada akhir subbab, pembaca sanggup membedakan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dari faktor Keamanannya dan memilih pendekatan yang tepat untuk masing-masing di dalam pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok</li>
    <li>Kegiatan pokok: memeriksa kriteria kekakuan terpisah dari kriteria kekuatan</li>
    <li>Data kunci: batas suhu operasi, pencatatan angka penentu, margin terhadap beban puncak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok yang memuat pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok. Pada akhir subbab, pembaca sanggup membedakan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok</li>
    <li>Kegiatan pokok: menulis urutan kejadian menuju kerusakan total</li>
    <li>Data kunci: perubahan warna permukaan, retak permukaan, panas berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok diambil kasus yang memuat pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah, lalu pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok. Pada akhir subbab, pembaca sanggup membedakan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok</li>
    <li>Kegiatan pokok: membaca kode katalog dari seri sampai kelas bebannya</li>
    <li>Data kunci: perkakas pemasangan, syarat pelumasan awal, kode seri katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok diambil kasus yang memuat pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan, lalu pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok</li>
    <li>Kegiatan pokok: memperkirakan orde besaran dari hubungan paling kasar</li>
    <li>Data kunci: kondisi batas idealisasi, nama pemeriksa dan tanggal, pemeriksaan orde besaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok diambil kasus yang memuat pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan, lalu pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok untuk dipakai pada bab berikutnya, "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara pengaruh Massa Tersebar versus Massa Terpusat pada Frekuensi Balok: Pemeriksaan Silang terhadap Hitungan Tangan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu; Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu; Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu; Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu</li>
    <li>Kegiatan pokok: membaca kode katalog dari seri sampai kelas bebannya</li>
    <li>Data kunci: batas putaran katalog, kode seri katalog, perkakas pemasangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu diambil kasus yang memuat metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan, lalu metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan meletakkan bekal bagi seluruh rangkaian metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Ke depan, hasilnya diteruskan ke "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu</li>
    <li>Kegiatan pokok: memperkirakan orde besaran dari hubungan paling kasar</li>
    <li>Data kunci: catatan pada lembar hitung, keputusan terima atau hitung ulang, pemeriksaan orde besaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu diambil kasus yang memuat metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan, lalu metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Pada akhir subbab, pembaca sanggup membedakan metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu</li>
    <li>Kegiatan pokok: menempatkan deteksi dini sebelum tahap perakitan dimulai</li>
    <li>Data kunci: baris tabel bergeser, pembacaan alat ukur, arah beban terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu</li>
    <li>Kegiatan pokok: mengacu pada kriteria penentu hasil perhitungan</li>
    <li>Data kunci: syarat pembatal keputusan, tanggal serta pemberi persetujuan, alasan kandidat gugur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu diambil kasus yang memuat metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir, lalu metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada keputusan desain akhir untuk metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu</li>
    <li>Kegiatan pokok: memperbarui daftar notasi terhadap buku pegangan rujukan</li>
    <li>Data kunci: tegangan izin (MPa), torsi terpasang (N·m), tegangan izin (MPa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi; simbol; dan Satuannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu</li>
    <li>Kegiatan pokok: menjelaskan makna fisik perubahan tanda hasil persamaan</li>
    <li>Data kunci: batas tegangan izin, kondisi tumpuan ujung, rentang putaran operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu hanya dibahas dari sisi persamaan kerja dan asumsinya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu untuk dipakai pada bab berikutnya, "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil metode Rayleigh untuk Estimasi Frekuensi Alami Terendah Sistem Kontinu: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya; Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya; Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya; Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil poros Berputar sebagai Sistem Kontinu dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk poros Berputar sebagai Sistem Kontinu</li>
    <li>Pokok kecepatan Kritis Majemuknya pada subbab ini</li>
    <li>Kegiatan pokok: menulis kandidat gugur beserta angka penyebab gugurnya</li>
    <li>Data kunci: penentu akhir suku cadang, syarat pembatal keputusan, margin keamanan terpilih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — poros Berputar sebagai Sistem Kontinu; kecepatan Kritis Majemuknya: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya diringkas oleh pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus poros Berputar sebagai Sistem Kontinu dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data poros Berputar sebagai Sistem Kontinu yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya meletakkan bekal bagi seluruh rangkaian poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Ke depan, hasilnya diteruskan ke "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai poros Berputar sebagai Sistem Kontinu — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk poros Berputar sebagai Sistem Kontinu</li>
    <li>Pokok kecepatan Kritis Majemuknya pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan penulisan huruf Yunani dan cara bacanya</li>
    <li>Data kunci: putaran poros (rpm), torsi terpasang (N·m), tegangan izin (MPa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — poros Berputar sebagai Sistem Kontinu; kecepatan Kritis Majemuknya: Notasi; simbol — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus poros Berputar sebagai Sistem Kontinu dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data poros Berputar sebagai Sistem Kontinu yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok poros Berputar sebagai Sistem Kontinu tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk poros Berputar sebagai Sistem Kontinu</li>
    <li>Pokok kecepatan Kritis Majemuknya pada subbab ini</li>
    <li>Kegiatan pokok: membedakan bentuk sederhana awal dan bentuk lengkap akhir</li>
    <li>Data kunci: asumsi beban statis ekivalen, batas tegangan izin, rentang putaran operasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (poros Berputar sebagai Sistem Kontinu; kecepatan Kritis Majemuknya: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya yang memuat poros Berputar sebagai Sistem Kontinu: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada poros Berputar sebagai Sistem Kontinu diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya hanya dibahas dari sisi persamaan kerja dan asumsinya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok poros Berputar sebagai Sistem Kontinu tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk poros Berputar sebagai Sistem Kontinu</li>
    <li>Pokok kecepatan Kritis Majemuknya pada subbab ini</li>
    <li>Kegiatan pokok: menyusun langkah dari masukan menuju keluaran</li>
    <li>Data kunci: pemeriksaan satuan tiap langkah, pemeriksaan defleksi atau kekakuan, pembulatan ukuran ke standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — poros Berputar sebagai Sistem Kontinu; kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus poros Berputar sebagai Sistem Kontinu dari awal sampai akhir: rumusan soal, penerapan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data poros Berputar sebagai Sistem Kontinu yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok poros Berputar sebagai Sistem Kontinu tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk poros Berputar sebagai Sistem Kontinu</li>
    <li>Pokok kecepatan Kritis Majemuknya pada subbab ini</li>
    <li>Kegiatan pokok: memilih baris tabel dari perpotongan dua besaran penentu</li>
    <li>Data kunci: catatan kaki tabel, kurva faktor koreksi, kolom putaran atau ukuran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (poros Berputar sebagai Sistem Kontinu; kecepatan Kritis Majemuknya: Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar diringkas oleh pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus poros Berputar sebagai Sistem Kontinu dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data poros Berputar sebagai Sistem Kontinu yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok poros Berputar sebagai Sistem Kontinu tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk poros Berputar sebagai Sistem Kontinu</li>
    <li>Pokok kecepatan Kritis Majemuknya pada subbab ini</li>
    <li>Kegiatan pokok: menaikkan faktor pada bagian yang tak terperiksa selama layanan</li>
    <li>Data kunci: syarat diterima atau ditolak, pencatatan angka penentu, tegangan luluh material</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (poros Berputar sebagai Sistem Kontinu; kecepatan Kritis Majemuknya: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya diringkas oleh pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus poros Berputar sebagai Sistem Kontinu dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data poros Berputar sebagai Sistem Kontinu yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah batas aman dan faktor keamanan pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil poros Berputar sebagai Sistem Kontinu dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk poros Berputar sebagai Sistem Kontinu</li>
    <li>Pokok kecepatan Kritis Majemuknya pada subbab ini</li>
    <li>Kegiatan pokok: menulis urutan kejadian menuju kerusakan total</li>
    <li>Data kunci: panas berlebih, deformasi permanen, panas berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — poros Berputar sebagai Sistem Kontinu; kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus poros Berputar sebagai Sistem Kontinu dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data poros Berputar sebagai Sistem Kontinu yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya untuk dipakai pada bab berikutnya, "Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil poros Berputar sebagai Sistem Kontinu dan Kecepatan Kritis Majemuknya: Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis; Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis; Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis; Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis</li>
    <li>Kegiatan pokok: mengumpulkan dan memeriksa kelengkapan data awal</li>
    <li>Data kunci: ukuran akhir siap gambar, pengulangan hitung bila margin tipis, ukuran akhir siap gambar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis diambil kasus yang memuat kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah, lalu kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah meletakkan bekal bagi seluruh rangkaian kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Ke depan, hasilnya diteruskan ke "Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah, kekeliruan khas pembaca adalah tertukar antara kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis</li>
    <li>Kegiatan pokok: membaca skala logaritmik memakai perbandingan nilai</li>
    <li>Data kunci: pembulatan ke arah aman, skala sumbu grafik, satuan kepala kolom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis</li>
    <li>Kegiatan pokok: menerima hasil dari kriteria yang paling mengendalikan</li>
    <li>Data kunci: tegangan luluh material, batas defleksi fungsional, tegangan kerja terbesar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman; faktor Keamanannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis yang memuat kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Pada akhir subbab, pembaca sanggup membedakan kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis</li>
    <li>Kegiatan pokok: menangani mode tak teramati dengan perhitungan umur</li>
    <li>Data kunci: retak permukaan, keausan berlebih, panas berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis</li>
    <li>Kegiatan pokok: membandingkan alternatif merek pada kapasitas dan ukuran pasang</li>
    <li>Data kunci: ukuran pasang dan suaian, alternatif merek setara, perkakas pemasangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis untuk dipakai pada bab berikutnya, "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis: Pemilihan Komponen dari Katalog Pabrikan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam kesalahan Memakai Rumus Balok Statik untuk Frekuensi Dinamis. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23; Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23; Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23; Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Pada akhir subbab, pembaca sanggup membedakan hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dari FEA Buku 23: Mode Gagal yang Harus Dicegah dan memilih pendekatan yang tepat untuk masing-masing di dalam hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk hubungan Sistem Kontinu dengan Model Jeffcott Buku 29</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menjadwalkan pemeriksaan sebelum tanda awal muncul</li>
    <li>Data kunci: pola kegagalan tipikal, keausan berlebih, jadwal pemeriksaan berkala</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — hubungan Sistem Kontinu dengan Model Jeffcott Buku 29; FEA Buku 23: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 yang memuat hubungan Sistem Kontinu dengan Model Jeffcott Buku 29: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Mode Gagal yang Harus Dicegah meletakkan bekal bagi seluruh rangkaian hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Ke depan, hasilnya diteruskan ke "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk hubungan Sistem Kontinu dengan Model Jeffcott Buku 29</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menulis daftar kandidat gugur beserta alasan teknisnya</li>
    <li>Data kunci: ukuran pasang dan suaian, ukuran pasang dan suaian, kode seri katalog</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (hubungan Sistem Kontinu dengan Model Jeffcott Buku 29; FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 yang memuat hubungan Sistem Kontinu dengan Model Jeffcott Buku 29: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Pada akhir subbab, pembaca sanggup membedakan hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dari FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan dan memilih pendekatan yang tepat untuk masing-masing di dalam hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk hubungan Sistem Kontinu dengan Model Jeffcott Buku 29</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan kedua hasil bertemu dalam sebaran data masukan</li>
    <li>Data kunci: nama pemeriksa dan tanggal, nama pemeriksa dan tanggal, data ukur lapangan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — hubungan Sistem Kontinu dengan Model Jeffcott Buku 29; FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 diambil kasus yang memuat hubungan Sistem Kontinu dengan Model Jeffcott Buku 29, lalu hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk hubungan Sistem Kontinu dengan Model Jeffcott Buku 29</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: menyusun daftar periksa satu halaman sebelum gambar dilepas</li>
    <li>Data kunci: arah beban terbalik, koreksi setempat yang sah, jejak kesalahan pada angka lain</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — hubungan Sistem Kontinu dengan Model Jeffcott Buku 29; FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 yang memuat hubungan Sistem Kontinu dengan Model Jeffcott Buku 29: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah kesalahan penerapan di bengkel pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk hubungan Sistem Kontinu dengan Model Jeffcott Buku 29</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: mengacu pada kriteria penentu hasil perhitungan</li>
    <li>Data kunci: margin keamanan terpilih, tanggal serta pemberi persetujuan, syarat pembatal keputusan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (hubungan Sistem Kontinu dengan Model Jeffcott Buku 29; FEA Buku 23: Keputusan Desain Akhir; alasan Teknisnya) diurai lebih dulu, sebab kekeliruan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 diambil kasus yang memuat hubungan Sistem Kontinu dengan Model Jeffcott Buku 29, lalu hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk hubungan Sistem Kontinu dengan Model Jeffcott Buku 29</li>
    <li>Pokok FEA Buku 23 pada subbab ini</li>
    <li>Kegiatan pokok: memperbarui daftar notasi terhadap buku pegangan rujukan</li>
    <li>Data kunci: modul atau diametral pitch, sudut tekan (derajat), modul atau diametral pitch</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (hubungan Sistem Kontinu dengan Model Jeffcott Buku 29; FEA Buku 23: Notasi; simbol) diurai lebih dulu, sebab kekeliruan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 yang memuat hubungan Sistem Kontinu dengan Model Jeffcott Buku 29: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada notasi dan satuan untuk hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal hubungan Sistem Kontinu dengan Model Jeffcott Buku 29 dan FEA Buku 23 untuk dipakai pada bab berikutnya, "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin; Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin; Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin; Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok studi Penutup: Frekuensi Alami Poros Panjang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk studi Penutup: Frekuensi Alami Poros Panjang</li>
    <li>Pokok balok Jembatan Mesin pada subbab ini</li>
    <li>Kegiatan pokok: membatasi koreksi setempat pada kesalahan yang tidak merambat</li>
    <li>Data kunci: pemeriksaan sebelum rakit, pembacaan alat ukur, daftar periksa satu halaman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (studi Penutup: Frekuensi Alami Poros Panjang; balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin diambil kasus yang memuat studi Penutup: Frekuensi Alami Poros Panjang, lalu studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data studi Penutup: Frekuensi Alami Poros Panjang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah kesalahan penerapan di bengkel pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel meletakkan bekal bagi seluruh rangkaian studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Ke depan, hasilnya diteruskan ke "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, kekeliruan khas pembaca adalah tertukar antara studi Penutup: Frekuensi Alami Poros Panjang dan balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Pada akhir subbab, pembaca sanggup membedakan studi Penutup: Frekuensi Alami Poros Panjang dari balok Jembatan Mesin: Keputusan Desain Akhir dan memilih pendekatan yang tepat untuk masing-masing di dalam studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk studi Penutup: Frekuensi Alami Poros Panjang</li>
    <li>Pokok balok Jembatan Mesin pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan pertukaran margin keamanan dan biaya dalam angka</li>
    <li>Data kunci: kemudahan pasang dan ganti, tanggal serta pemberi persetujuan, alasan kandidat gugur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — studi Penutup: Frekuensi Alami Poros Panjang; balok Jembatan Mesin: Keputusan Desain Akhir; alasan Teknisnya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin diambil kasus yang memuat studi Penutup: Frekuensi Alami Poros Panjang, lalu studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data studi Penutup: Frekuensi Alami Poros Panjang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada keputusan desain akhir untuk studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil studi Penutup: Frekuensi Alami Poros Panjang dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk studi Penutup: Frekuensi Alami Poros Panjang</li>
    <li>Pokok balok Jembatan Mesin pada subbab ini</li>
    <li>Kegiatan pokok: memperbarui daftar notasi terhadap buku pegangan rujukan</li>
    <li>Data kunci: kekasaran permukaan Ra (µm), putaran poros (rpm), jari-jari fillet (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — studi Penutup: Frekuensi Alami Poros Panjang; balok Jembatan Mesin: Notasi; simbol — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin yang memuat studi Penutup: Frekuensi Alami Poros Panjang: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada studi Penutup: Frekuensi Alami Poros Panjang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok studi Penutup: Frekuensi Alami Poros Panjang tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk studi Penutup: Frekuensi Alami Poros Panjang</li>
    <li>Pokok balok Jembatan Mesin pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa dimensi tiap suku sebelum angka dimasukkan</li>
    <li>Data kunci: batas tegangan izin, asumsi beban statis ekivalen, distribusi beban tidak merata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (studi Penutup: Frekuensi Alami Poros Panjang; balok Jembatan Mesin: Persamaan Kerja; asumsi Pemakaiannya) diurai lebih dulu, sebab kekeliruan pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin yang memuat studi Penutup: Frekuensi Alami Poros Panjang: diketahui dan ditanyakan ditulis lebih dulu, pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) diterapkan pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada studi Penutup: Frekuensi Alami Poros Panjang diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin hanya dibahas dari sisi persamaan kerja dan asumsinya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai studi Penutup: Frekuensi Alami Poros Panjang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk studi Penutup: Frekuensi Alami Poros Panjang</li>
    <li>Pokok balok Jembatan Mesin pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa hasil antara pada tiap pemberhentian langkah</li>
    <li>Data kunci: pengulangan hitung bila margin tipis, pemeriksaan tegangan yang terjadi, data beban dan putaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — studi Penutup: Frekuensi Alami Poros Panjang; balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus studi Penutup: Frekuensi Alami Poros Panjang dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data studi Penutup: Frekuensi Alami Poros Panjang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Pada akhir subbab, pembaca sanggup membedakan studi Penutup: Frekuensi Alami Poros Panjang dari balok Jembatan Mesin: Pembacaan Tabel dan memilih pendekatan yang tepat untuk masing-masing di dalam studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk studi Penutup: Frekuensi Alami Poros Panjang</li>
    <li>Pokok balok Jembatan Mesin pada subbab ini</li>
    <li>Kegiatan pokok: membaca kurva tanpa meneruskan keluar rentang datanya</li>
    <li>Data kunci: interpolasi antarbaris, nomor tabel dan edisi standar, satuan kepala kolom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — studi Penutup: Frekuensi Alami Poros Panjang; balok Jembatan Mesin: Pembacaan Tabel; grafik Standar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus studi Penutup: Frekuensi Alami Poros Panjang dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data studi Penutup: Frekuensi Alami Poros Panjang yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai studi Penutup: Frekuensi Alami Poros Panjang — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk studi Penutup: Frekuensi Alami Poros Panjang</li>
    <li>Pokok balok Jembatan Mesin pada subbab ini</li>
    <li>Kegiatan pokok: memilih faktor keamanan dari ketidakpastian beban dan material</li>
    <li>Data kunci: kriteria kekakuan, margin terhadap beban puncak, margin terhadap beban puncak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — studi Penutup: Frekuensi Alami Poros Panjang; balok Jembatan Mesin: Kriteria Batas Aman; faktor Keamanannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin diambil kasus yang memuat studi Penutup: Frekuensi Alami Poros Panjang, lalu studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data studi Penutup: Frekuensi Alami Poros Panjang dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin untuk dipakai pada bab berikutnya, "Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan studi Penutup: Frekuensi Alami Poros Panjang dan Balok Jembatan Mesin dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil; Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil; Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil; Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil</li>
    <li>Kegiatan pokok: memeriksa dimensi tiap suku sebelum angka dimasukkan</li>
    <li>Data kunci: rentang putaran operasi, batas tegangan izin, pengaruh beban kejut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya meletakkan bekal bagi seluruh rangkaian latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Ke depan, hasilnya diteruskan ke "Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Pada akhir subbab, pembaca sanggup membedakan latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil</li>
    <li>Kegiatan pokok: menulis urutan hitung agar dapat diulang perancang lain</li>
    <li>Data kunci: ukuran akhir siap gambar, pembulatan ukuran ke standar, pencatatan hasil antara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil</li>
    <li>Kegiatan pokok: meminta pembacaan ulang oleh pemeriksa kedua</li>
    <li>Data kunci: pembulatan ke arah aman, daerah larangan ekstrapolasi, skala sumbu grafik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil yang memuat latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil</li>
    <li>Kegiatan pokok: mencatat penolakan beserta angka pelanggarannya</li>
    <li>Data kunci: margin terhadap beban puncak, batas suhu operasi, margin terhadap beban puncak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil yang memuat latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah batas aman dan faktor keamanan pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil</li>
    <li>Kegiatan pokok: menandai kegagalan berulang sebagai penyebab sistemik</li>
    <li>Data kunci: retak permukaan, bunyi tidak normal, umur pakai tersisa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil diambil kasus yang memuat latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah, lalu latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil untuk dipakai pada bab berikutnya, "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah, kekeliruan khas pembaca adalah tertukar antara latihan Menghitung Frekuensi Balok Kantilever Pembawa Motor Kecil: Mode Gagal yang Harus Dicegah dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata; Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata; Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata; Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata</li>
    <li>Kegiatan pokok: memeriksa beban puncak dan beban normal secara terpisah</li>
    <li>Data kunci: kriteria kekakuan, batas suhu operasi, pencatatan angka penentu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dan Faktor Keamanannya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dan Faktor Keamanannya bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dan Faktor Keamanannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata diambil kasus yang memuat pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman, lalu pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dan Faktor Keamanannya dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dan Faktor Keamanannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah batas aman dan faktor keamanan pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dan Faktor Keamanannya meletakkan bekal bagi seluruh rangkaian pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Ke depan, hasilnya diteruskan ke "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Pada akhir subbab, pembaca sanggup membedakan pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata</li>
    <li>Kegiatan pokok: memetakan tanda awal kerusakan yang dapat diamati</li>
    <li>Data kunci: jadwal pemeriksaan berkala, pitting atau skor, panas berlebih</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata yang memuat pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah: diketahui dan ditanyakan ditulis lebih dulu, pakem derajat kebebasan = jumlah koordinat bebas penentu gerak diterapkan pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah mode gagal yang dicegah pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata</li>
    <li>Kegiatan pokok: memastikan ketersediaan suku cadang selama umur mesin</li>
    <li>Data kunci: kode seri katalog, batas putaran katalog, kapasitas beban dinamis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata yang memuat pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan: diketahui dan ditanyakan ditulis lebih dulu, pakem derajat kebebasan = jumlah koordinat bebas penentu gerak diterapkan pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemilihan dari katalog pabrikan untuk pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata</li>
    <li>Kegiatan pokok: menyatakan kedua hasil bertemu dalam sebaran data masukan</li>
    <li>Data kunci: toleransi selisih persen, sumber selisih utama, kondisi batas idealisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata</li>
    <li>Kegiatan pokok: membatasi koreksi setempat pada kesalahan yang tidak merambat</li>
    <li>Data kunci: satuan tertukar, diameter dalam dan luar tertukar, tanda tegangan terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah kesalahan penerapan di bengkel pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Pada akhir subbab, pembaca sanggup membedakan pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dari alasan Teknisnya dan memilih pendekatan yang tepat untuk masing-masing di dalam pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata</li>
    <li>Kegiatan pokok: menjadikan ketersediaan suku cadang penentu akhir kandidat setara</li>
    <li>Data kunci: margin keamanan terpilih, penentu akhir suku cadang, syarat pembatal keputusan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dan Alasan Teknisnya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dan Alasan Teknisnya bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dan Alasan Teknisnya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata diambil kasus yang memuat pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir, lalu pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dan Alasan Teknisnya dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dan Alasan Teknisnya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada keputusan desain akhir untuk pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata untuk dipakai pada bab berikutnya, "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan pengaruh Kekakuan Tumpuan Elastis terhadap Frekuensi Balok Nyata dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok; Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok; Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok; Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok getaran Membran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk getaran Membran</li>
    <li>Pokok pelat Sekilas di Luar Keluarga Batang Balok pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan kedua hasil bertemu dalam sebaran data masukan</li>
    <li>Data kunci: rumus perkiraan kasar, toleransi selisih persen, kondisi batas idealisasi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Getaran Mekanik — isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — getaran Membran; pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok diambil kasus yang memuat getaran Membran, lalu getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data getaran Membran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan meletakkan bekal bagi seluruh rangkaian getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Ke depan, hasilnya diteruskan ke "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok dengan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara getaran Membran dan pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Pada akhir subbab, pembaca sanggup membedakan getaran Membran dari pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan memilih pendekatan yang tepat untuk masing-masing di dalam getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk getaran Membran</li>
    <li>Pokok pelat Sekilas di Luar Keluarga Batang Balok pada subbab ini</li>
    <li>Kegiatan pokok: membesarkan akibat kesalahan terhadap margin yang tersedia</li>
    <li>Data kunci: pemeriksaan sebelum rakit, arah beban terbalik, koreksi setempat yang sah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Pembaca dikenalkan pada kosakata pokoknya — getaran Membran; pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus getaran Membran dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data getaran Membran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Pada akhir subbab, pembaca sanggup membedakan getaran Membran dari pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan memilih pendekatan yang tepat untuk masing-masing di dalam getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk getaran Membran</li>
    <li>Pokok pelat Sekilas di Luar Keluarga Batang Balok pada subbab ini</li>
    <li>Kegiatan pokok: mengacu pada kriteria penentu hasil perhitungan</li>
    <li>Data kunci: syarat pembatal keputusan, angka terpilih untuk gambar kerja, rekaman alasan teknis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan Alasan Teknisnya, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Pembaca dikenalkan pada kosakata pokoknya — getaran Membran; pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan Alasan Teknisnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan Alasan Teknisnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok yang memuat getaran Membran: diketahui dan ditanyakan ditulis lebih dulu, pakem derajat kebebasan = jumlah koordinat bebas penentu gerak diterapkan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan Alasan Teknisnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Membran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan Alasan Teknisnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok hanya dibahas dari sisi keputusan desain akhir. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil getaran Membran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk getaran Membran</li>
    <li>Pokok pelat Sekilas di Luar Keluarga Batang Balok pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa konsistensi dimensi satuan turunan</li>
    <li>Data kunci: lebar muka (mm), gaya tangensial (N), tegangan izin (MPa)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — getaran Membran; pelat Sekilas di Luar Keluarga Batang Balok: Notasi; simbol — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok yang memuat getaran Membran: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Membran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil getaran Membran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk getaran Membran</li>
    <li>Pokok pelat Sekilas di Luar Keluarga Batang Balok pada subbab ini</li>
    <li>Kegiatan pokok: membedakan bentuk sederhana awal dan bentuk lengkap akhir</li>
    <li>Data kunci: asumsi beban statis ekivalen, distribusi beban tidak merata, kondisi tumpuan ujung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Pembaca dikenalkan pada kosakata pokoknya — getaran Membran; pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok yang memuat getaran Membran: diketahui dan ditanyakan ditulis lebih dulu, pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF diterapkan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Membran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah persamaan kerja dan asumsinya pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai getaran Membran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk getaran Membran</li>
    <li>Pokok pelat Sekilas di Luar Keluarga Batang Balok pada subbab ini</li>
    <li>Kegiatan pokok: menutup hitungan dengan ukuran terpilih siap gambar kerja</li>
    <li>Data kunci: pemilihan ukuran awal dari tabel, pengulangan hitung bila margin tipis, pembulatan ukuran ke standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Pembaca dikenalkan pada kosakata pokoknya — getaran Membran; pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok yang memuat getaran Membran: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Membran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (isolasi mulai efektif di atas akar 2 kali fn); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok getaran Membran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk getaran Membran</li>
    <li>Pokok pelat Sekilas di Luar Keluarga Batang Balok pada subbab ini</li>
    <li>Kegiatan pokok: membulatkan hasil bacaan ke arah yang aman</li>
    <li>Data kunci: nomor tabel dan edisi standar, kolom putaran atau ukuran, nomor tabel dan edisi standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pembacaan Tabel dan Grafik Standar dipahami mengikuti pakem kelompok Getaran Mekanik — resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Unsur istilah yang menyusunnya (getaran Membran; pelat Sekilas di Luar Keluarga Batang Balok: Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pembacaan Tabel dan Grafik Standar bertumpu pada pakem kelompok ini: isolasi mulai efektif di atas akar 2 kali fn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pembacaan Tabel dan Grafik Standar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok diambil kasus yang memuat getaran Membran, lalu getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pembacaan Tabel dan Grafik Standar dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data getaran Membran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pembacaan Tabel dan Grafik Standar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok untuk dipakai pada bab berikutnya, "Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan getaran Membran dan Pelat Sekilas di Luar Keluarga Batang Balok dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok; Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok; Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok; Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil syarat Batas Campuran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk syarat Batas Campuran</li>
    <li>Pokok bacaan Tabel Koefisien Frekuensi Balok pada subbab ini</li>
    <li>Kegiatan pokok: menuliskan indeks bawah pembeda nilai poros dan lubang</li>
    <li>Data kunci: jari-jari fillet (mm), diameter nominal (mm), jari-jari fillet (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (syarat Batas Campuran; bacaan Tabel Koefisien Frekuensi Balok: Notasi; simbol) diurai lebih dulu, sebab kekeliruan pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus syarat Batas Campuran dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data syarat Batas Campuran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Notasi, Simbol, dan Satuannya meletakkan bekal bagi seluruh rangkaian syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Ke depan, hasilnya diteruskan ke "Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Pada akhir subbab, pembaca sanggup membedakan syarat Batas Campuran dari bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan memilih pendekatan yang tepat untuk masing-masing di dalam syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk syarat Batas Campuran</li>
    <li>Pokok bacaan Tabel Koefisien Frekuensi Balok pada subbab ini</li>
    <li>Kegiatan pokok: mencatat asumsi beban, tumpuan, dan material pendampingnya</li>
    <li>Data kunci: faktor beban aplikasi, pengaruh beban kejut, pengaruh beban kejut</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — syarat Batas Campuran; bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok diambil kasus yang memuat syarat Batas Campuran, lalu syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data syarat Batas Campuran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai syarat Batas Campuran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk syarat Batas Campuran</li>
    <li>Pokok bacaan Tabel Koefisien Frekuensi Balok pada subbab ini</li>
    <li>Kegiatan pokok: menyusun langkah dari masukan menuju keluaran</li>
    <li>Data kunci: pemeriksaan satuan tiap langkah, pemeriksaan tegangan yang terjadi, pembulatan ukuran ke standar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (syarat Batas Campuran; bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok diambil kasus yang memuat syarat Batas Campuran, lalu syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data syarat Batas Campuran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah prosedur hitung bertahap pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah, kekeliruan khas pembaca adalah tertukar antara syarat Batas Campuran dan bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok syarat Batas Campuran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk syarat Batas Campuran</li>
    <li>Pokok bacaan Tabel Koefisien Frekuensi Balok pada subbab ini</li>
    <li>Kegiatan pokok: membaca skala logaritmik memakai perbandingan nilai</li>
    <li>Data kunci: skala sumbu grafik, baris beban terdekat, pembulatan ke arah aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Istilah penyusunnya — syarat Batas Campuran; bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus syarat Batas Campuran dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data syarat Batas Campuran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai syarat Batas Campuran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk syarat Batas Campuran</li>
    <li>Pokok bacaan Tabel Koefisien Frekuensi Balok pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa kriteria kekakuan terpisah dari kriteria kekuatan</li>
    <li>Data kunci: kriteria kekakuan, syarat diterima atau ditolak, faktor keamanan beban tak pasti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (syarat Batas Campuran; bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman; faktor Keamanannya) diurai lebih dulu, sebab kekeliruan pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus syarat Batas Campuran dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data syarat Batas Campuran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok untuk dipakai pada bab berikutnya, "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil syarat Batas Campuran dan Bacaan Tabel Koefisien Frekuensi Balok: Kriteria Batas Aman dan Faktor Keamanannya sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas; Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas; Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas; Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Pada akhir subbab, pembaca sanggup membedakan getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel dari grafik Standar dan memilih pendekatan yang tepat untuk masing-masing di dalam getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas</li>
    <li>Kegiatan pokok: membaca skala logaritmik memakai perbandingan nilai</li>
    <li>Data kunci: satuan kepala kolom, nomor tabel dan edisi standar, satuan kepala kolom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel; grafik Standar) diurai lebih dulu, sebab kekeliruan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas yang memuat getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel: diketahui dan ditanyakan ditulis lebih dulu, pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF diterapkan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pembacaan tabel dan grafik standar pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel dan Grafik Standar meletakkan bekal bagi seluruh rangkaian getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Ke depan, hasilnya diteruskan ke "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas</li>
    <li>Kegiatan pokok: memeriksa beban puncak dan beban normal secara terpisah</li>
    <li>Data kunci: batas suhu operasi, tegangan luluh material, syarat diterima atau ditolak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Pembaca dikenalkan pada kosakata pokoknya — getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman; faktor Keamanannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas yang memuat getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% diterapkan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas hanya dibahas dari sisi batas aman dan faktor keamanan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas</li>
    <li>Kegiatan pokok: memilih perubahan desain pencegah yang paling menurunkan risiko</li>
    <li>Data kunci: pola kegagalan tipikal, keausan berlebih, pitting atau skor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah dari awal sampai akhir: rumusan soal, penerapan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada mode gagal yang dicegah untuk getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas</li>
    <li>Kegiatan pokok: menulis daftar kandidat gugur beserta alasan teknisnya</li>
    <li>Data kunci: ketersediaan suku cadang, alasan kandidat gugur, alternatif merek setara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Istilah penyusunnya — getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: isolasi mulai efektif di atas akar 2 kali fn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas diambil kasus yang memuat getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan, lalu getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas hanya dibahas dari sisi pemilihan dari katalog pabrikan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas</li>
    <li>Kegiatan pokok: menahan hasil yang menyimpang jauh dari perkiraan kasar</li>
    <li>Data kunci: kondisi batas idealisasi, rumus perkiraan kasar, toleransi selisih persen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemeriksaan silang hitungan pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem isolasi mulai efektif di atas akar 2 kali fn; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas</li>
    <li>Kegiatan pokok: menyusun daftar periksa satu halaman sebelum gambar dilepas</li>
    <li>Data kunci: baris tabel bergeser, baris tabel bergeser, tanda tegangan terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas hanya dibahas dari sisi kesalahan penerapan di bengkel. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas untuk dipakai pada bab berikutnya, "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam getaran Lentur Balok dengan Massa Terpusat di Tengah Bentang Sekilas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas; Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas; Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas; Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok frekuensi Tali tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk frekuensi Tali</li>
    <li>Pokok kabel Terentang untuk Saluran pada subbab ini</li>
    <li>Pokok jembatan Kabel Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: menulis daftar kandidat gugur beserta alasan teknisnya</li>
    <li>Data kunci: alasan kandidat gugur, kelas toleransi komponen, kapasitas beban dinamis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemilihan Komponen dari Katalog Pabrikan dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — frekuensi Tali; kabel Terentang untuk Saluran; jembatan Kabel Sekilas: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemilihan Komponen dari Katalog Pabrikan bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemilihan Komponen dari Katalog Pabrikan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas diambil kasus yang memuat frekuensi Tali, lalu frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemilihan Komponen dari Katalog Pabrikan dikerjakan mengikuti pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data frekuensi Tali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemilihan Komponen dari Katalog Pabrikan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas hanya dibahas dari sisi pemilihan dari katalog pabrikan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemilihan Komponen dari Katalog Pabrikan meletakkan bekal bagi seluruh rangkaian frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Ke depan, hasilnya diteruskan ke "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok frekuensi Tali tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk frekuensi Tali</li>
    <li>Pokok kabel Terentang untuk Saluran pada subbab ini</li>
    <li>Pokok jembatan Kabel Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan toleransi selisih sebelum membandingkan dua hasil</li>
    <li>Data kunci: pemeriksaan orde besaran, sumber selisih utama, catatan pada lembar hitung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (frekuensi Tali; kabel Terentang untuk Saluran; jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas diambil kasus yang memuat frekuensi Tali, lalu frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan dikerjakan mengikuti pakem isolasi mulai efektif di atas akar 2 kali fn sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data frekuensi Tali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas dengan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan, kekeliruan khas pembaca adalah tertukar antara frekuensi Tali dan kabel Terentang untuk Saluran, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai frekuensi Tali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk frekuensi Tali</li>
    <li>Pokok kabel Terentang untuk Saluran pada subbab ini</li>
    <li>Pokok jembatan Kabel Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: membatasi koreksi setempat pada kesalahan yang tidak merambat</li>
    <li>Data kunci: pemeriksaan sebelum rakit, arah beban terbalik, tanda tegangan terbalik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dipahami mengikuti pakem kelompok Getaran Mekanik — rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (frekuensi Tali; kabel Terentang untuk Saluran; jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel) diurai lebih dulu, sebab kekeliruan pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel bertumpu pada pakem kelompok ini: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas diambil kasus yang memuat frekuensi Tali, lalu frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dikerjakan mengikuti pakem derajat kebebasan = jumlah koordinat bebas penentu gerak sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data frekuensi Tali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas dengan pakem isolasi mulai efektif di atas akar 2 kali fn; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, kekeliruan khas pembaca adalah tertukar antara frekuensi Tali dan kabel Terentang untuk Saluran, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai frekuensi Tali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk frekuensi Tali</li>
    <li>Pokok kabel Terentang untuk Saluran pada subbab ini</li>
    <li>Pokok jembatan Kabel Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan angka terpilih beserta syarat pembatalnya</li>
    <li>Data kunci: syarat pembatal keputusan, kemudahan pasang dan ganti, rekaman alasan teknis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — frekuensi Tali; kabel Terentang untuk Saluran; jembatan Kabel Sekilas: Keputusan Desain Akhir — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus frekuensi Tali dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data frekuensi Tali yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok frekuensi Tali tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk frekuensi Tali</li>
    <li>Pokok kabel Terentang untuk Saluran pada subbab ini</li>
    <li>Pokok jembatan Kabel Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: menetapkan penulisan huruf Yunani dan cara bacanya</li>
    <li>Data kunci: jari-jari fillet (mm), tegangan izin (MPa), gaya tangensial (N)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Notasi, Simbol, dan Satuannya, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — frekuensi Tali; kabel Terentang untuk Saluran; jembatan Kabel Sekilas: Notasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Notasi, Simbol, dan Satuannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Notasi, Simbol, dan Satuannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas yang memuat frekuensi Tali: diketahui dan ditanyakan ditulis lebih dulu, pakem isolasi mulai efektif di atas akar 2 kali fn diterapkan pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Notasi, Simbol, dan Satuannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada frekuensi Tali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Notasi, Simbol, dan Satuannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada notasi dan satuan untuk frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai frekuensi Tali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk frekuensi Tali</li>
    <li>Pokok kabel Terentang untuk Saluran pada subbab ini</li>
    <li>Pokok jembatan Kabel Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: memeriksa dimensi tiap suku sebelum angka dimasukkan</li>
    <li>Data kunci: rentang putaran operasi, pengaruh beban kejut, koefisien gesek permukaan kontak</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (frekuensi Tali; kabel Terentang untuk Saluran; jembatan Kabel Sekilas: Persamaan Kerja) diurai lebih dulu, sebab kekeliruan pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas yang memuat frekuensi Tali: diketahui dan ditanyakan ditulis lebih dulu, pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) diterapkan pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada frekuensi Tali diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas hanya dibahas dari sisi persamaan kerja dan asumsinya. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai frekuensi Tali — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk frekuensi Tali</li>
    <li>Pokok kabel Terentang untuk Saluran pada subbab ini</li>
    <li>Pokok jembatan Kabel Sekilas pada subbab ini</li>
    <li>Kegiatan pokok: mengembalikan langkah ke data masukan bila pemeriksaan gagal</li>
    <li>Data kunci: pemeriksaan tegangan yang terjadi, pencatatan hasil antara, margin terhadap batas izin</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah dipahami mengikuti pakem kelompok Getaran Mekanik — frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — frekuensi Tali; kabel Terentang untuk Saluran; jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah bertumpu pada pakem kelompok ini: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas diambil kasus yang memuat frekuensi Tali, lalu frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah dikerjakan mengikuti pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data frekuensi Tali dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada prosedur hitung bertahap untuk frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas untuk dipakai pada bab berikutnya, "Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas". Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas dengan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada frekuensi Tali dan Kabel Terentang untuk Saluran dan Jembatan Kabel Sekilas: Prosedur Hitung Langkah demi Langkah, kekeliruan khas pembaca adalah tertukar antara frekuensi Tali dan kabel Terentang untuk Saluran, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas; Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas; Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas; Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas</li>
    <li>Kegiatan pokok: menyatakan pertukaran margin keamanan dan biaya dalam angka</li>
    <li>Data kunci: rekaman alasan teknis, syarat pembatal keputusan, kemudahan pasang dan ganti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Pembaca dikenalkan pada kosakata pokoknya — balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya meletakkan bekal bagi seluruh rangkaian balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Ke depan, hasilnya diteruskan ke "Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas</li>
    <li>Kegiatan pokok: menyatakan satuan sudut, putaran, dan torsi secara eksplisit</li>
    <li>Data kunci: jari-jari fillet (mm), kekasaran permukaan Ra (µm), putaran poros (rpm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, Simbol, dan Satuannya dipahami mengikuti pakem kelompok Getaran Mekanik — resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Istilah penyusunnya — balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi; simbol; dan Satuannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, Simbol, dan Satuannya bertumpu pada pakem kelompok ini: derajat kebebasan = jumlah koordinat bebas penentu gerak. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, Simbol, dan Satuannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas diambil kasus yang memuat balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, lalu balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, Simbol, dan Satuannya dikerjakan mengikuti pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, Simbol, dan Satuannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah notasi dan satuan pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas dengan pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas</li>
    <li>Kegiatan pokok: menetapkan rentang masukan tempat persamaan tetap berlaku</li>
    <li>Data kunci: beban kerja terukur, kondisi tumpuan ujung, kondisi tumpuan ujung</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya dipahami mengikuti pakem kelompok Getaran Mekanik — derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja; asumsi Pemakaiannya — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya bertumpu pada pakem kelompok ini: isolasi mulai efektif di atas akar 2 kali fn. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas diambil kasus yang memuat balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja, lalu balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya dikerjakan mengikuti pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konstruksi dan Perancangan Mekanikal, subbab ini menempati simpul yang menghubungkan balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas dengan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas</li>
    <li>Kegiatan pokok: mengonversi satuan pada awal langkah hitung</li>
    <li>Data kunci: pencatatan hasil antara, pemeriksaan tegangan yang terjadi, pencatatan hasil antara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah, dibaca persis dalam pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Pembaca dikenalkan pada kosakata pokoknya — balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas yang memuat balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah: diketahui dan ditanyakan ditulis lebih dulu, pakem derajat kebebasan = jumlah koordinat bebas penentu gerak diterapkan pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada prosedur hitung bertahap untuk balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Persamaan Kerja dan Asumsi Pemakaiannya" sebagai bekal masuk; tanpa bekal itu, balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas</li>
    <li>Kegiatan pokok: membaca kurva tanpa meneruskan keluar rentang datanya</li>
    <li>Data kunci: interpolasi antarbaris, nomor tabel dan edisi standar, catatan kaki tabel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: isolasi mulai efektif di atas akar 2 kali fn. Istilah penyusunnya — balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas yang memuat balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel: diketahui dan ditanyakan ditulis lebih dulu, pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) diterapkan pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas hanya dibahas dari sisi pembacaan tabel dan grafik standar. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal balok Bertumpuan Elastis Berlapis sebagai Model Fondasi Mesin Sekilas untuk dipakai pada bab berikutnya, "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur". Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur; Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur; Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur; Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah secara tepat dalam rangkaian modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai modus Tinggi Balok — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur hitung bertahap untuk modus Tinggi Balok</li>
    <li>Pokok jarak Simpulnya untuk Penempatan Sensor Ukur pada subbab ini</li>
    <li>Kegiatan pokok: mengembalikan langkah ke data masukan bila pemeriksaan gagal</li>
    <li>Data kunci: data beban dan putaran, data beban dan putaran, pencatatan hasil antara</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Unsur istilah yang menyusunnya (modus Tinggi Balok; jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah) diurai lebih dulu, sebab kekeliruan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah diringkas oleh pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus modus Tinggi Balok dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data modus Tinggi Balok yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur hanya dibahas dari sisi prosedur hitung bertahap. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah meletakkan bekal bagi seluruh rangkaian modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Ke depan, hasilnya diteruskan ke "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel dan Grafik Standar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel dan Grafik Standar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel dan Grafik Standar secara tepat dalam rangkaian modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai modus Tinggi Balok — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembacaan tabel dan grafik standar untuk modus Tinggi Balok</li>
    <li>Pokok jarak Simpulnya untuk Penempatan Sensor Ukur pada subbab ini</li>
    <li>Kegiatan pokok: meminta pembacaan ulang oleh pemeriksa kedua</li>
    <li>Data kunci: baris beban terdekat, baris beban terdekat, pembulatan ke arah aman</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel dan Grafik Standar, dibaca persis dalam pakem kelompok Getaran Mekanik: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Istilah penyusunnya — modus Tinggi Balok; jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel; grafik Standar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel dan Grafik Standar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel dan Grafik Standar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur yang memuat modus Tinggi Balok: diketahui dan ditanyakan ditulis lebih dulu, pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF diterapkan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel dan Grafik Standar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada modus Tinggi Balok diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel dan Grafik Standar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pembacaan tabel dan grafik standar untuk modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Prosedur Hitung Langkah demi Langkah" sebagai bekal masuk; tanpa bekal itu, modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel dan Grafik Standar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman dan Faktor Keamanannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman dan Faktor Keamanannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman dan Faktor Keamanannya secara tepat dalam rangkaian modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok modus Tinggi Balok tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas aman dan faktor keamanan untuk modus Tinggi Balok</li>
    <li>Pokok jarak Simpulnya untuk Penempatan Sensor Ukur pada subbab ini</li>
    <li>Kegiatan pokok: menaikkan faktor pada bagian yang tak terperiksa selama layanan</li>
    <li>Data kunci: faktor keamanan beban tak pasti, tegangan kerja terbesar, faktor keamanan beban tak pasti</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman dan Faktor Keamanannya, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Pembaca dikenalkan pada kosakata pokoknya — modus Tinggi Balok; jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman; faktor Keamanannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman dan Faktor Keamanannya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman dan Faktor Keamanannya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur yang memuat modus Tinggi Balok: diketahui dan ditanyakan ditulis lebih dulu, pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF diterapkan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman dan Faktor Keamanannya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada modus Tinggi Balok diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman dan Faktor Keamanannya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada batas aman dan faktor keamanan untuk modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pembacaan Tabel dan Grafik Standar" sebagai bekal masuk; tanpa bekal itu, modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman dan Faktor Keamanannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem derajat kebebasan = jumlah koordinat bebas penentu gerak dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil modus Tinggi Balok dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk modus Tinggi Balok</li>
    <li>Pokok jarak Simpulnya untuk Penempatan Sensor Ukur pada subbab ini</li>
    <li>Kegiatan pokok: menjadwalkan pemeriksaan sebelum tanda awal muncul</li>
    <li>Data kunci: deformasi permanen, keausan berlebih, bunyi tidak normal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Unsur istilah yang menyusunnya (modus Tinggi Balok; jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur yang memuat modus Tinggi Balok: diketahui dan ditanyakan ditulis lebih dulu, pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF diterapkan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada modus Tinggi Balok diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah mode gagal yang dicegah pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Kriteria Batas Aman dan Faktor Keamanannya" sebagai bekal masuk; tanpa bekal itu, modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai modus Tinggi Balok — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk modus Tinggi Balok</li>
    <li>Pokok jarak Simpulnya untuk Penempatan Sensor Ukur pada subbab ini</li>
    <li>Kegiatan pokok: mencatat syarat pelumasan awal dan perkakas pemasangannya</li>
    <li>Data kunci: ketersediaan suku cadang, alasan kandidat gugur, kapasitas beban dinamis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: derajat kebebasan = jumlah koordinat bebas penentu gerak. Istilah penyusunnya — modus Tinggi Balok; jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan diringkas oleh pakem kelompok berikut: isolasi mulai efektif di atas akar 2 kali fn. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus modus Tinggi Balok dari awal sampai akhir: rumusan soal, penerapan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data modus Tinggi Balok yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pemilihan dari katalog pabrikan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai modus Tinggi Balok — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk modus Tinggi Balok</li>
    <li>Pokok jarak Simpulnya untuk Penempatan Sensor Ukur pada subbab ini</li>
    <li>Kegiatan pokok: menyatakan kedua hasil bertemu dalam sebaran data masukan</li>
    <li>Data kunci: sumber selisih utama, keputusan terima atau hitung ulang, pembanding dua kriteria</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (modus Tinggi Balok; jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan) diurai lebih dulu, sebab kekeliruan pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: derajat kebebasan = jumlah koordinat bebas penentu gerak. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus modus Tinggi Balok dari awal sampai akhir: rumusan soal, penerapan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data modus Tinggi Balok yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada pemeriksaan silang hitungan untuk modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur untuk dipakai pada bab berikutnya, "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi". Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam modus Tinggi Balok dan Jarak Simpulnya untuk Penempatan Sensor Ukur. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Batang, Balok, dan Poros yang Bergetar: Frekuensi Alami Sistem Kontinu" (rumpun Getaran Mekanik). Isi bab bergerak melalui batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi; Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi; Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi; Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan frekuensi alami sistem kontinu sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah secara tepat dalam rangkaian batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Pada akhir subbab, pembaca sanggup membedakan batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mode gagal yang dicegah untuk batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi</li>
    <li>Kegiatan pokok: menjadwalkan pemeriksaan sebelum tanda awal muncul</li>
    <li>Data kunci: pola kegagalan tipikal, panas berlebih, retak permukaan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah, dibaca persis dalam pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Unsur istilah yang menyusunnya (batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah) diurai lebih dulu, sebab kekeliruan pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi yang memuat batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah: diketahui dan ditanyakan ditulis lebih dulu, pakem derajat kebebasan = jumlah koordinat bebas penentu gerak diterapkan pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi hanya dibahas dari sisi mode gagal yang dicegah. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah meletakkan bekal bagi seluruh rangkaian batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Ke depan, hasilnya diteruskan ke "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem isolasi mulai efektif di atas akar 2 kali fn dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan secara tepat dalam rangkaian batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan dari katalog pabrikan untuk batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi</li>
    <li>Kegiatan pokok: menggugurkan kandidat yang ruang pasangnya tidak terpenuhi</li>
    <li>Data kunci: alternatif merek setara, syarat pelumasan awal, syarat pelumasan awal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan) diurai lebih dulu, sebab kekeliruan pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi hanya dibahas dari sisi pemilihan dari katalog pabrikan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Mode Gagal yang Harus Dicegah" sebagai bekal masuk; tanpa bekal itu, batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan secara tepat dalam rangkaian batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan silang hitungan untuk batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi</li>
    <li>Kegiatan pokok: mencatat angka pembanding, tanggal, dan nama pemeriksa</li>
    <li>Data kunci: sumber selisih utama, catatan pada lembar hitung, toleransi selisih persen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan dari awal sampai akhir: rumusan soal, penerapan pakem derajat kebebasan = jumlah koordinat bebas penentu gerak pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi hanya dibahas dari sisi pemeriksaan silang hitungan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemilihan Komponen dari Katalog Pabrikan" sebagai bekal masuk; tanpa bekal itu, batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel secara tepat dalam rangkaian batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Pada akhir subbab, pembaca sanggup membedakan batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan penerapan di bengkel untuk batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi</li>
    <li>Kegiatan pokok: menyusun daftar periksa satu halaman sebelum gambar dilepas</li>
    <li>Data kunci: baris tabel bergeser, daftar periksa satu halaman, diameter dalam dan luar tertukar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Istilah penyusunnya — batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada kesalahan penerapan di bengkel untuk batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Pemeriksaan Silang terhadap Hitungan Tangan" sebagai bekal masuk; tanpa bekal itu, batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan Alasan Teknisnya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan Alasan Teknisnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan Alasan Teknisnya secara tepat dalam rangkaian batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keputusan desain akhir untuk batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi</li>
    <li>Kegiatan pokok: menutup keputusan dengan tanggal dan pemberi persetujuannya</li>
    <li>Data kunci: alasan kandidat gugur, perbandingan antar-kandidat, rekaman alasan teknis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan Alasan Teknisnya, dibaca persis dalam pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Pembaca dikenalkan pada kosakata pokoknya — batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir; alasan Teknisnya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan Alasan Teknisnya.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan Alasan Teknisnya, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi yang memuat batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir: diketahui dan ditanyakan ditulis lebih dulu, pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan diterapkan pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan Alasan Teknisnya baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan Alasan Teknisnya, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah keputusan desain akhir pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Kesalahan Penerapan yang Lazim Terjadi di Bengkel" sebagai bekal masuk; tanpa bekal itu, batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan Alasan Teknisnya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konstruksi dan Perancangan Mekanikal, pokok ini bertumpu pada pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya secara tepat dalam rangkaian batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dan satuan untuk batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi</li>
    <li>Kegiatan pokok: menuliskan indeks bawah pembeda nilai poros dan lubang</li>
    <li>Data kunci: diameter nominal (mm), diameter nominal (mm), diameter nominal (mm)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Unsur istilah yang menyusunnya (batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi; simbol; dan Satuannya) diurai lebih dulu, sebab kekeliruan pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya diringkas oleh pakem kelompok berikut: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi dari awal sampai akhir: rumusan soal, penerapan pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat) pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi hanya dibahas dari sisi notasi dan satuan. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Keputusan Desain Akhir dan Alasan Teknisnya" sebagai bekal masuk; tanpa bekal itu, batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan Asumsi Pemakaiannya", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem rasio redaman zeta = c/(2 akar(km)) menentukan peluruhan; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan Asumsi Pemakaiannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan Asumsi Pemakaiannya secara tepat dalam rangkaian batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan kerja dan asumsinya untuk batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi</li>
    <li>Kegiatan pokok: memisahkan persamaan empiris dari persamaan analitis</li>
    <li>Data kunci: kondisi tumpuan ujung, pengaruh beban kejut, sifat material pada suhu kerja</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan Asumsi Pemakaiannya sebagaimana dirumuskan pakem kelompok Getaran Mekanik: rasio frekuensi 4:1 memangkas gaya tertransmisi sekitar 93%. Pembaca dikenalkan pada kosakata pokoknya — batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja; asumsi Pemakaiannya — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan Asumsi Pemakaiannya diringkas oleh pakem kelompok berikut: frekuensi natural fn = (1/2pi) akar(k/m) sistem SDOF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan Asumsi Pemakaiannya pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dari awal sampai akhir: rumusan soal, penerapan pakem isolasi mulai efektif di atas akar 2 kali fn pada batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan Asumsi Pemakaiannya, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan Asumsi Pemakaiannya dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berhenti pada persamaan kerja dan asumsinya untuk batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi. Hal-hal di luar itu, termasuk perluasan ke teori balok Timoshenko secara mendalam, getaran seismik struktur bangunan (di luar cakupan seri ini), dan analisis diskontinuitas kompleks berbasis FEA (prosedur dan validasinya milik Buku 23 (Konstruksi dan Perancangan Mekanikal)), mengikuti rujukan yang tertulis pada Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Notasi, Simbol, dan Satuannya" sebagai bekal masuk; tanpa bekal itu, batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan Asumsi Pemakaiannya kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Getaran Mekanik. Kedudukan subbab ini pada cabang Konstruksi dan Perancangan Mekanikal ditopang oleh pakem resonansi omega-r = omega-n akar(1 - 2 zeta kuadrat); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil batas Keberlakuan Teori Balok Ramping untuk Frekuensi Modus Tinggi: Persamaan Kerja dan Asumsi Pemakaiannya sebagai bahan mentahnya.</p>

  </details>

</details>
