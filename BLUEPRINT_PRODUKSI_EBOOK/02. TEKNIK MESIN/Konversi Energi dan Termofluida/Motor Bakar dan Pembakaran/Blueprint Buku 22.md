<h1>Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</h1>

<h2>Daftar Bab Buku 22</h2>

<p><strong>Batas Cakupan:</strong> Engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, crank/cam position, knock, IAT), aktuator (injektor, throttle ETC, boost), strategi kontrol (fuel injection, ignition timing, idle speed, closed-loop lambda, OBD-II — on-board diagnostics, freeze frame); diagnosis OBD-II (DTC code); etika remapping/ECU tuning; safety implications; CAN-bus engine diagnostics tingkat pengantar. TIDAK membahas pemrograman ECU mendalam (di luar cakupan seri ini), tidak membahas arsitektur ECU hardware (milik rumpun Sistem Tertanam dan Mikrokontroler di Kontrol Mekatronika dan Robotika), dan tidak membahas keselamatan siber kendaraan (di luar cakupan seri ini)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem detonasi berbeda dari penyalaan dini (pre-ignition) pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem BSFC mengukur konsumsi bahan bakar per satuan daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: AFR stoikiometri bensin ±14,7:1. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem BSFC mengukur konsumsi bahan bakar per satuan daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: BSFC mengukur konsumsi bahan bakar per satuan daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem detonasi berbeda dari penyalaan dini (pre-ignition) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping dengan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — BSFC mengukur konsumsi bahan bakar per satuan daya. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: detonasi berbeda dari penyalaan dini (pre-ignition). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping dengan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dimensi hitung terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang etika remapping/ECU tuning". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem AFR stoikiometri bensin ±14,7:1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Salah tafsir yang lazim tentang etika remapping/ECU tuning</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar etika remapping/ECU tuning; Penerapan etika remapping/ECU tuning pada kasus nyata; Salah tafsir yang lazim mengenai etika remapping/ECU tuning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang etika remapping/ECU tuning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian salah tafsir yang lazim tentang etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian etika remapping/ECU tuning dalam salah tafsir yang lazim tentang etika remapping/ECU tuning</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — angka oktan mengukur ketahanan bahan bakar terhadap knocking. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem AFR stoikiometri bensin ±14,7:1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang etika remapping/ECU tuning. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, etika remapping/ECU tuning meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang etika remapping/ECU tuning. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang etika remapping/ECU tuning dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian salah tafsir yang lazim tentang etika remapping/ECU tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok etika remapping/ECU tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang etika remapping/ECU tuning</li>
    <li>Pokok hubungan dasar etika remapping/ECU tuning pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: AFR stoikiometri bensin ±14,7:1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem detonasi berbeda dari penyalaan dini (pre-ignition) pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang etika remapping/ECU tuning. Ruang subbab sebelumnya ("Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan etika remapping/ECU tuning pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan etika remapping/ECU tuning pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada etika remapping/ECU tuning rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang etika remapping/ECU tuning. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem AFR stoikiometri bensin ±14,7:1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan etika remapping/ECU tuning pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian salah tafsir yang lazim tentang etika remapping/ECU tuning. Pada akhir subbab, pembaca sanggup membedakan etika remapping/ECU tuning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang etika remapping/ECU tuning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan etika remapping/ECU tuning pada kasus nyata dalam salah tafsir yang lazim tentang etika remapping/ECU tuning</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — AFR stoikiometri bensin ±14,7:1. Unsur istilah yang menyusunnya (etika remapping/ECU tuning) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang etika remapping/ECU tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: detonasi berbeda dari penyalaan dini (pre-ignition). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang etika remapping/ECU tuning. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar etika remapping/ECU tuning") dan subbab berikutnya ("Salah tafsir yang lazim mengenai etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang etika remapping/ECU tuning dengan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada etika remapping/ECU tuning, kekeliruan khas pembaca adalah tertukar antara etika remapping/ECU tuning dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian salah tafsir yang lazim tentang etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai etika remapping/ECU tuning dalam salah tafsir yang lazim tentang etika remapping/ECU tuning</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); kerangka kerja terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: AFR stoikiometri bensin ±14,7:1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang etika remapping/ECU tuning. Ruang subbab sebelumnya ("Penerapan etika remapping/ECU tuning pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan etika remapping/ECU tuning pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem BSFC mengukur konsumsi bahan bakar per satuan daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada etika remapping/ECU tuning ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (AFR stoikiometri bensin ±14,7:1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian salah tafsir yang lazim tentang etika remapping/ECU tuning. Pada akhir subbab, pembaca sanggup membedakan etika remapping/ECU tuning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang etika remapping/ECU tuning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai etika remapping/ECU tuning dalam salah tafsir yang lazim tentang etika remapping/ECU tuning</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; kerangka kerja terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Unsur istilah yang menyusunnya (etika remapping/ECU tuning) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang etika remapping/ECU tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang etika remapping/ECU tuning. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang etika remapping/ECU tuning untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang safety implications". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem detonasi berbeda dari penyalaan dini (pre-ignition) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Sejarah perkembangan pemahaman tentang safety implications</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui besaran penentu dan hubungan dasar safety implications; Mekanisme safety implications langkah demi langkah; Bukti, data, dan contoh pendukung safety implications; Penerapan safety implications pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang safety implications sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang safety implications. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok safety implications tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang safety implications</li>
    <li>Pokok hubungan dasar safety implications pada subbab ini</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; kerangka kerja terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah safety implications, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Unsur istilah yang menyusunnya (safety implications) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang safety implications umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks safety implications.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada safety implications, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang safety implications yang memuat safety implications: diketahui dan ditanyakan ditulis lebih dulu, pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 diterapkan pada safety implications baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada safety implications diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada safety implications, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang safety implications. Ruang subbab berikutnya ("Mekanisme safety implications langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, safety implications meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang safety implications. Ke depan, hasilnya diteruskan ke "Mekanisme safety implications langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem AFR stoikiometri bensin ±14,7:1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada safety implications ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BSFC mengukur konsumsi bahan bakar per satuan daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme safety implications langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang safety implications. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil safety implications dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme safety implications langkah demi langkah dalam sejarah perkembangan pemahaman tentang safety implications</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Istilah penyusunnya — safety implications — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang safety implications. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: AFR stoikiometri bensin ±14,7:1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang safety implications. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar safety implications") dan subbab berikutnya ("Bukti, data, dan contoh pendukung safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada safety implications rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang safety implications. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem AFR stoikiometri bensin ±14,7:1, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang safety implications. Pada akhir subbab, pembaca sanggup membedakan safety implications dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang safety implications.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang safety implications</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung safety implications pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah safety implications, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — safety implications — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang safety implications. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks safety implications.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada safety implications, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang safety implications yang memuat safety implications: diketahui dan ditanyakan ditulis lebih dulu, pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% diterapkan pada safety implications baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada safety implications diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada safety implications, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang safety implications. Ruang subbab sebelumnya ("Mekanisme safety implications langkah demi langkah") dan subbab berikutnya ("Penerapan safety implications pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme safety implications langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan safety implications pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem AFR stoikiometri bensin ±14,7:1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan safety implications pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang safety implications. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok safety implications tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan safety implications pada kasus nyata dalam sejarah perkembangan pemahaman tentang safety implications</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Unsur istilah yang menyusunnya (safety implications) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang safety implications umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang safety implications. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung safety implications") dan subbab berikutnya ("Salah tafsir yang lazim mengenai safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada safety implications rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang safety implications. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem detonasi berbeda dari penyalaan dini (pre-ignition), dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang safety implications. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai safety implications — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai safety implications dalam sejarah perkembangan pemahaman tentang safety implications</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; dimensi hitung terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: safety implications dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — AFR stoikiometri bensin ±14,7:1. Unsur istilah yang menyusunnya (safety implications) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang safety implications umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada safety implications bertumpu pada pakem kelompok ini: BSFC mengukur konsumsi bahan bakar per satuan daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal safety implications dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang safety implications diambil kasus yang memuat safety implications, lalu safety implications dikerjakan mengikuti pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data safety implications dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga safety implications harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang safety implications dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan safety implications pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan safety implications pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang safety implications dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada safety implications, kekeliruan khas pembaca adalah tertukar antara safety implications dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang safety implications. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai safety implications — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam safety implications dalam sejarah perkembangan pemahaman tentang safety implications</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); kerangka kerja terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: safety implications dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — AFR stoikiometri bensin ±14,7:1. Unsur istilah yang menyusunnya (safety implications) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang safety implications umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada safety implications bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal safety implications dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang safety implications diambil kasus yang memuat safety implications, lalu safety implications dikerjakan mengikuti pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data safety implications dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga safety implications harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang safety implications. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai safety implications") dan subbab berikutnya ("Sintesis sementara mengenai safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang safety implications dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang safety implications. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok safety implications tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai safety implications dalam sejarah perkembangan pemahaman tentang safety implications</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: AFR stoikiometri bensin ±14,7:1. Istilah penyusunnya — safety implications — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang safety implications. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang safety implications dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang safety implications untuk dipakai pada bab berikutnya, "Keterkaitan safety implications dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem BSFC mengukur konsumsi bahan bakar per satuan daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Keterkaitan safety implications dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian safety implications dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model safety implications; Salah tafsir yang lazim mengenai safety implications; Sejarah singkat pemahaman tentang safety implications. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan safety implications dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian safety implications dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian keterkaitan safety implications dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan safety implications dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan safety implications dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian safety implications dalam keterkaitan safety implications dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Istilah penyusunnya — safety implications — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan safety implications dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem BSFC mengukur konsumsi bahan bakar per satuan daya pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan safety implications dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, safety implications meletakkan bekal bagi seluruh rangkaian keterkaitan safety implications dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian keterkaitan safety implications dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai safety implications — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan safety implications dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model safety implications pada subbab ini</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah safety implications, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Istilah penyusunnya — safety implications — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan safety implications dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks safety implications.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada safety implications, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan safety implications dengan bahasan lain di buku ini yang memuat safety implications: diketahui dan ditanyakan ditulis lebih dulu, pakem detonasi berbeda dari penyalaan dini (pre-ignition) diterapkan pada safety implications baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada safety implications diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada safety implications, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan safety implications dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian safety implications dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian safety implications dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian keterkaitan safety implications dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai safety implications — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai safety implications dalam keterkaitan safety implications dengan bahasan lain di buku ini</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dimensi hitung terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: AFR stoikiometri bensin ±14,7:1. Unsur istilah yang menyusunnya (safety implications) diurai lebih dulu, sebab kekeliruan pada keterkaitan safety implications dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem detonasi berbeda dari penyalaan dini (pre-ignition) pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan safety implications dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model safety implications") dan subbab berikutnya ("Sejarah singkat pemahaman tentang safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada safety implications rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan safety implications dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian keterkaitan safety implications dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok safety implications tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang safety implications dalam keterkaitan safety implications dengan bahasan lain di buku ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Unsur istilah yang menyusunnya (safety implications) diurai lebih dulu, sebab kekeliruan pada keterkaitan safety implications dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan safety implications dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai safety implications") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem AFR stoikiometri bensin ±14,7:1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian keterkaitan safety implications dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok safety implications tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam safety implications dalam keterkaitan safety implications dengan bahasan lain di buku ini</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: AFR stoikiometri bensin ±14,7:1. Pembaca dikenalkan pada kosakata pokoknya — safety implications — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan safety implications dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem BSFC mengukur konsumsi bahan bakar per satuan daya pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan safety implications dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang safety implications") dan subbab berikutnya ("Sintesis sementara mengenai safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem detonasi berbeda dari penyalaan dini (pre-ignition); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian keterkaitan safety implications dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan safety implications dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan safety implications dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai safety implications dalam keterkaitan safety implications dengan bahasan lain di buku ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: safety implications dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Istilah penyusunnya — safety implications — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan safety implications dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada safety implications bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal safety implications dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan safety implications dengan bahasan lain di buku ini diambil kasus yang memuat safety implications, lalu safety implications dikerjakan mengikuti pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data safety implications dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga safety implications harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan safety implications dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan safety implications dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Pendalaman: diagnosis OBD-II (DTC code)". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan keterkaitan safety implications dengan bahasan lain di buku ini dengan pakem AFR stoikiometri bensin ±14,7:1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Pendalaman: diagnosis OBD-II (DTC code)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code); Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah; Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code); Penerapan diagnosis OBD-II (DTC code) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: diagnosis OBD-II (DTC code) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian pendalaman: diagnosis OBD-II (DTC code). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagnosis OBD-II (DTC code) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: diagnosis OBD-II (DTC code)</li>
    <li>Pokok hubungan dasar diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada pendalaman: diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, diagnosis OBD-II (DTC code) meletakkan bekal bagi seluruh rangkaian pendalaman: diagnosis OBD-II (DTC code). Ke depan, hasilnya diteruskan ke "Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem AFR stoikiometri bensin ±14,7:1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagnosis OBD-II (DTC code) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (angka oktan mengukur ketahanan bahan bakar terhadap knocking); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian pendalaman: diagnosis OBD-II (DTC code). Pada akhir subbab, pembaca sanggup membedakan diagnosis OBD-II (DTC code) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: diagnosis OBD-II (DTC code).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme diagnosis OBD-II (DTC code) langkah demi langkah dalam pendalaman: diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagnosis OBD-II (DTC code) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BSFC mengukur konsumsi bahan bakar per satuan daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian pendalaman: diagnosis OBD-II (DTC code). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagnosis OBD-II (DTC code) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: diagnosis OBD-II (DTC code)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; kerangka kerja terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Pembaca dikenalkan pada kosakata pokoknya — diagnosis OBD-II (DTC code) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: diagnosis OBD-II (DTC code), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah") dan subbab berikutnya ("Penerapan diagnosis OBD-II (DTC code) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan diagnosis OBD-II (DTC code) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem detonasi berbeda dari penyalaan dini (pre-ignition) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan diagnosis OBD-II (DTC code) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian pendalaman: diagnosis OBD-II (DTC code). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagnosis OBD-II (DTC code) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan diagnosis OBD-II (DTC code) pada kasus nyata dalam pendalaman: diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; dimensi hitung terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: AFR stoikiometri bensin ±14,7:1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan pendalaman: diagnosis OBD-II (DTC code) dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada diagnosis OBD-II (DTC code), kekeliruan khas pembaca adalah tertukar antara diagnosis OBD-II (DTC code) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian pendalaman: diagnosis OBD-II (DTC code). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagnosis OBD-II (DTC code) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: diagnosis OBD-II (DTC code)</li>
    <li>Pokok kegagalan model diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem detonasi berbeda dari penyalaan dini (pre-ignition) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan diagnosis OBD-II (DTC code) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan diagnosis OBD-II (DTC code) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan pendalaman: diagnosis OBD-II (DTC code) dengan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian pendalaman: diagnosis OBD-II (DTC code). Pada akhir subbab, pembaca sanggup membedakan diagnosis OBD-II (DTC code) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: diagnosis OBD-II (DTC code).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code) dalam pendalaman: diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; dimensi hitung terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada pendalaman: diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: BSFC mengukur konsumsi bahan bakar per satuan daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem AFR stoikiometri bensin ±14,7:1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan pendalaman: diagnosis OBD-II (DTC code) dengan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada diagnosis OBD-II (DTC code), kekeliruan khas pembaca adalah tertukar antara diagnosis OBD-II (DTC code) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian pendalaman: diagnosis OBD-II (DTC code). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagnosis OBD-II (DTC code) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code) dalam pendalaman: diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Pembaca dikenalkan pada kosakata pokoknya — diagnosis OBD-II (DTC code) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: diagnosis OBD-II (DTC code), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem detonasi berbeda dari penyalaan dini (pre-ignition) pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: diagnosis OBD-II (DTC code) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada diagnosis OBD-II (DTC code)". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem BSFC mengukur konsumsi bahan bakar per satuan daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Besaran dan hubungan kunci pada diagnosis OBD-II (DTC code)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code); Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code); Penerapan diagnosis OBD-II (DTC code) pada kasus nyata; Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada diagnosis OBD-II (DTC code)</li>
    <li>Pokok hubungan dasar diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem AFR stoikiometri bensin ±14,7:1 pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, diagnosis OBD-II (DTC code) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada diagnosis OBD-II (DTC code) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BSFC mengukur konsumsi bahan bakar per satuan daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada diagnosis OBD-II (DTC code)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Pembaca dikenalkan pada kosakata pokoknya — diagnosis OBD-II (DTC code) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada diagnosis OBD-II (DTC code), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Penerapan diagnosis OBD-II (DTC code) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan diagnosis OBD-II (DTC code) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan diagnosis OBD-II (DTC code) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan diagnosis OBD-II (DTC code) pada kasus nyata dalam besaran dan hubungan kunci pada diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada diagnosis OBD-II (DTC code), kekeliruan khas pembaca adalah tertukar antara diagnosis OBD-II (DTC code) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagnosis OBD-II (DTC code) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada diagnosis OBD-II (DTC code)</li>
    <li>Pokok kegagalan model diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Penerapan diagnosis OBD-II (DTC code) pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan diagnosis OBD-II (DTC code) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam diagnosis OBD-II (DTC code) dalam besaran dan hubungan kunci pada diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) untuk dipakai pada bab berikutnya, "Diagnosis OBD-II (DTC code)". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada diagnosis OBD-II (DTC code) dengan pakem BSFC mengukur konsumsi bahan bakar per satuan daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Diagnosis OBD-II (DTC code)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code); Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code); Sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code); Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan diagnosis OBD-II (DTC code) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam diagnosis OBD-II (DTC code)</li>
    <li>Pokok hubungan dasar diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem BSFC mengukur konsumsi bahan bakar per satuan daya diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, diagnosis OBD-II (DTC code) meletakkan bekal bagi seluruh rangkaian diagnosis OBD-II (DTC code). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem AFR stoikiometri bensin ±14,7:1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagnosis OBD-II (DTC code) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (detonasi berbeda dari penyalaan dini (pre-ignition)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code) dalam diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: AFR stoikiometri bensin ±14,7:1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan diagnosis OBD-II (DTC code) dengan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada diagnosis OBD-II (DTC code), kekeliruan khas pembaca adalah tertukar antara diagnosis OBD-II (DTC code) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian diagnosis OBD-II (DTC code). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagnosis OBD-II (DTC code) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code) dalam diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; kerangka kerja terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: AFR stoikiometri bensin ±14,7:1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem detonasi berbeda dari penyalaan dini (pre-ignition) pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian diagnosis OBD-II (DTC code). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagnosis OBD-II (DTC code) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code) dalam diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: AFR stoikiometri bensin ±14,7:1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Sintesis sementara mengenai diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagnosis OBD-II (DTC code) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (AFR stoikiometri bensin ±14,7:1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai diagnosis OBD-II (DTC code) dalam diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; kerangka kerja terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal diagnosis OBD-II (DTC code) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai etika remapping/ECU tuning". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Bukti dan data mengenai etika remapping/ECU tuning</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung etika remapping/ECU tuning; Penerapan etika remapping/ECU tuning pada kasus nyata; Batas keabsahan dan kegagalan model etika remapping/ECU tuning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai etika remapping/ECU tuning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian bukti dan data mengenai etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian etika remapping/ECU tuning dalam bukti dan data mengenai etika remapping/ECU tuning</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai etika remapping/ECU tuning. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, etika remapping/ECU tuning meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai etika remapping/ECU tuning. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian bukti dan data mengenai etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai etika remapping/ECU tuning</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung etika remapping/ECU tuning pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai etika remapping/ECU tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan etika remapping/ECU tuning pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan etika remapping/ECU tuning pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai etika remapping/ECU tuning dengan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan etika remapping/ECU tuning pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian bukti dan data mengenai etika remapping/ECU tuning. Pada akhir subbab, pembaca sanggup membedakan etika remapping/ECU tuning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai etika remapping/ECU tuning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan etika remapping/ECU tuning pada kasus nyata dalam bukti dan data mengenai etika remapping/ECU tuning</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — angka oktan mengukur ketahanan bahan bakar terhadap knocking. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai etika remapping/ECU tuning. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung etika remapping/ECU tuning") dan subbab berikutnya ("Batas keabsahan dan kegagalan model etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai etika remapping/ECU tuning dengan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada etika remapping/ECU tuning, kekeliruan khas pembaca adalah tertukar antara etika remapping/ECU tuning dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian bukti dan data mengenai etika remapping/ECU tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok etika remapping/ECU tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai etika remapping/ECU tuning</li>
    <li>Pokok kegagalan model etika remapping/ECU tuning pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem detonasi berbeda dari penyalaan dini (pre-ignition) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai etika remapping/ECU tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan etika remapping/ECU tuning pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan etika remapping/ECU tuning pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai etika remapping/ECU tuning dengan pakem AFR stoikiometri bensin ±14,7:1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian bukti dan data mengenai etika remapping/ECU tuning. Pada akhir subbab, pembaca sanggup membedakan etika remapping/ECU tuning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai etika remapping/ECU tuning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait etika remapping/ECU tuning dalam bukti dan data mengenai etika remapping/ECU tuning</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Unsur istilah yang menyusunnya (etika remapping/ECU tuning) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai etika remapping/ECU tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai etika remapping/ECU tuning. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model etika remapping/ECU tuning") dan subbab berikutnya ("Sejarah singkat pemahaman tentang etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem BSFC mengukur konsumsi bahan bakar per satuan daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian bukti dan data mengenai etika remapping/ECU tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok etika remapping/ECU tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang etika remapping/ECU tuning dalam bukti dan data mengenai etika remapping/ECU tuning</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — AFR stoikiometri bensin ±14,7:1. Unsur istilah yang menyusunnya (etika remapping/ECU tuning) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai etika remapping/ECU tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai etika remapping/ECU tuning. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait etika remapping/ECU tuning") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai etika remapping/ECU tuning dengan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian bukti dan data mengenai etika remapping/ECU tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok etika remapping/ECU tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam etika remapping/ECU tuning dalam bukti dan data mengenai etika remapping/ECU tuning</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem detonasi berbeda dari penyalaan dini (pre-ignition) diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai etika remapping/ECU tuning. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai etika remapping/ECU tuning untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 langkah demi langkah; Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata; Batas keabsahan dan kegagalan model engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2; Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Pokok o2 langkah demi langkah pada subbab ini</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; kerangka kerja terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Pembaca dikenalkan pada kosakata pokoknya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP: diketahui dan ditanyakan ditulis lebih dulu, pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 diterapkan pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ke depan, hasilnya diteruskan ke "Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem detonasi berbeda dari penyalaan dini (pre-ignition) dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok engine management system (EMS/ECU): sensor-sensor (MAF/MAP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Pokok o2 pada kasus nyata pada subbab ini</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; kerangka kerja terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: AFR stoikiometri bensin ±14,7:1. Istilah penyusunnya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diringkas oleh pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari awal sampai akhir: rumusan soal, penerapan pakem BSFC mengukur konsumsi bahan bakar per satuan daya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data engine management system (EMS/ECU): sensor-sensor (MAF/MAP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pada akhir subbab, pembaca sanggup membedakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Pokok kegagalan model engine management system (EMS/ECU): sensor-sensor (MAF/MAP pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Pembaca dikenalkan pada kosakata pokoknya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diringkas oleh pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari awal sampai akhir: rumusan soal, penerapan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data engine management system (EMS/ECU): sensor-sensor (MAF/MAP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem AFR stoikiometri bensin ±14,7:1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Pembaca dikenalkan pada kosakata pokoknya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diringkas oleh pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari awal sampai akhir: rumusan soal, penerapan pakem detonasi berbeda dari penyalaan dini (pre-ignition) pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data engine management system (EMS/ECU): sensor-sensor (MAF/MAP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem BSFC mengukur konsumsi bahan bakar per satuan daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Unsur istilah yang menyusunnya (engine management system (EMS/ECU): sensor-sensor (MAF/MAP) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP: diketahui dan ditanyakan ditulis lebih dulu, pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% diterapkan pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; kerangka kerja terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Pembaca dikenalkan pada kosakata pokoknya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 bertumpu pada pakem kelompok ini: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diambil kasus yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP, lalu engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dikerjakan mengikuti pakem detonasi berbeda dari penyalaan dini (pre-ignition) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui besaran penentu dan hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2; Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata; Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2; Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Pokok hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Istilah penyusunnya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 bertumpu pada pakem kelompok ini: detonasi berbeda dari penyalaan dini (pre-ignition). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diambil kasus yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP, lalu engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dikerjakan mengikuti pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ke depan, hasilnya diteruskan ke "Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, kekeliruan khas pembaca adalah tertukar antara engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pada akhir subbab, pembaca sanggup membedakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Pokok o2 pada kasus nyata pada subbab ini</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; kerangka kerja terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Istilah penyusunnya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diringkas oleh pakem kelompok berikut: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari awal sampai akhir: rumusan soal, penerapan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data engine management system (EMS/ECU): sensor-sensor (MAF/MAP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") dan subbab berikutnya ("Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem detonasi berbeda dari penyalaan dini (pre-ignition); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok engine management system (EMS/ECU): sensor-sensor (MAF/MAP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; kerangka kerja terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Unsur istilah yang menyusunnya (engine management system (EMS/ECU): sensor-sensor (MAF/MAP) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diringkas oleh pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari awal sampai akhir: rumusan soal, penerapan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data engine management system (EMS/ECU): sensor-sensor (MAF/MAP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — detonasi berbeda dari penyalaan dini (pre-ignition). Pembaca dikenalkan pada kosakata pokoknya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diambil kasus yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP, lalu engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dimensi hitung terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 bertumpu pada pakem kelompok ini: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diambil kasus yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP, lalu engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dikerjakan mengikuti pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan pakem AFR stoikiometri bensin ±14,7:1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, kekeliruan khas pembaca adalah tertukar antara engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; kerangka kerja terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Unsur istilah yang menyusunnya (engine management system (EMS/ECU): sensor-sensor (MAF/MAP) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diambil kasus yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP, lalu engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dikerjakan mengikuti pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") dan subbab berikutnya ("Sintesis sementara mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan pakem AFR stoikiometri bensin ±14,7:1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Pembaca dikenalkan pada kosakata pokoknya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 bertumpu pada pakem kelompok ini: detonasi berbeda dari penyalaan dini (pre-ignition). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diambil kasus yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP, lalu engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dikerjakan mengikuti pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 untuk dipakai pada bab berikutnya, "Studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar; Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar; Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar; Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai CAN-bus engine diagnostics tingkat pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar pada subbab ini</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CAN-bus engine diagnostics tingkat pengantar, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: AFR stoikiometri bensin ±14,7:1. Istilah penyusunnya — CAN-bus engine diagnostics tingkat pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CAN-bus engine diagnostics tingkat pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata yang memuat CAN-bus engine diagnostics tingkat pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem BSFC mengukur konsumsi bahan bakar per satuan daya diterapkan pada CAN-bus engine diagnostics tingkat pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CAN-bus engine diagnostics tingkat pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CAN-bus engine diagnostics tingkat pengantar meletakkan bekal bagi seluruh rangkaian studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CAN-bus engine diagnostics tingkat pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata</li>
    <li>Pokok kegagalan model CAN-bus engine diagnostics tingkat pengantar pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CAN-bus engine diagnostics tingkat pengantar dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Unsur istilah yang menyusunnya (CAN-bus engine diagnostics tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CAN-bus engine diagnostics tingkat pengantar bertumpu pada pakem kelompok ini: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CAN-bus engine diagnostics tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata diambil kasus yang memuat CAN-bus engine diagnostics tingkat pengantar, lalu CAN-bus engine diagnostics tingkat pengantar dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CAN-bus engine diagnostics tingkat pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CAN-bus engine diagnostics tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar") dan subbab berikutnya ("Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata dengan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan CAN-bus engine diagnostics tingkat pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CAN-bus engine diagnostics tingkat pengantar dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — detonasi berbeda dari penyalaan dini (pre-ignition). Unsur istilah yang menyusunnya (CAN-bus engine diagnostics tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CAN-bus engine diagnostics tingkat pengantar bertumpu pada pakem kelompok ini: AFR stoikiometri bensin ±14,7:1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CAN-bus engine diagnostics tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata diambil kasus yang memuat CAN-bus engine diagnostics tingkat pengantar, lalu CAN-bus engine diagnostics tingkat pengantar dikerjakan mengikuti pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CAN-bus engine diagnostics tingkat pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CAN-bus engine diagnostics tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar") dan subbab berikutnya ("Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata dengan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CAN-bus engine diagnostics tingkat pengantar, kekeliruan khas pembaca adalah tertukar antara CAN-bus engine diagnostics tingkat pengantar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CAN-bus engine diagnostics tingkat pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CAN-bus engine diagnostics tingkat pengantar, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Pembaca dikenalkan pada kosakata pokoknya — CAN-bus engine diagnostics tingkat pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CAN-bus engine diagnostics tingkat pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata yang memuat CAN-bus engine diagnostics tingkat pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% diterapkan pada CAN-bus engine diagnostics tingkat pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CAN-bus engine diagnostics tingkat pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem BSFC mengukur konsumsi bahan bakar per satuan daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai CAN-bus engine diagnostics tingkat pengantar — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang CAN-bus engine diagnostics tingkat pengantar dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CAN-bus engine diagnostics tingkat pengantar sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Istilah penyusunnya — CAN-bus engine diagnostics tingkat pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CAN-bus engine diagnostics tingkat pengantar diringkas oleh pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CAN-bus engine diagnostics tingkat pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CAN-bus engine diagnostics tingkat pengantar dari awal sampai akhir: rumusan soal, penerapan pakem detonasi berbeda dari penyalaan dini (pre-ignition) pada CAN-bus engine diagnostics tingkat pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CAN-bus engine diagnostics tingkat pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CAN-bus engine diagnostics tingkat pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem AFR stoikiometri bensin ±14,7:1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CAN-bus engine diagnostics tingkat pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CAN-bus engine diagnostics tingkat pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam CAN-bus engine diagnostics tingkat pengantar dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; dimensi hitung terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CAN-bus engine diagnostics tingkat pengantar, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Istilah penyusunnya — CAN-bus engine diagnostics tingkat pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CAN-bus engine diagnostics tingkat pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata yang memuat CAN-bus engine diagnostics tingkat pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem BSFC mengukur konsumsi bahan bakar per satuan daya diterapkan pada CAN-bus engine diagnostics tingkat pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CAN-bus engine diagnostics tingkat pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang CAN-bus engine diagnostics tingkat pengantar") dan subbab berikutnya ("Sintesis sementara mengenai CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem AFR stoikiometri bensin ±14,7:1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CAN-bus engine diagnostics tingkat pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai CAN-bus engine diagnostics tingkat pengantar dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; kerangka kerja terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CAN-bus engine diagnostics tingkat pengantar, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: AFR stoikiometri bensin ±14,7:1. Pembaca dikenalkan pada kosakata pokoknya — CAN-bus engine diagnostics tingkat pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CAN-bus engine diagnostics tingkat pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata yang memuat CAN-bus engine diagnostics tingkat pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking diterapkan pada CAN-bus engine diagnostics tingkat pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CAN-bus engine diagnostics tingkat pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: CAN-bus engine diagnostics tingkat pengantar pada sistem nyata untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang diagnosis OBD-II (DTC code)". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Batas keabsahan uraian tentang diagnosis OBD-II (DTC code)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code); Penerapan diagnosis OBD-II (DTC code) pada kasus nyata; Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang diagnosis OBD-II (DTC code) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagnosis OBD-II (DTC code) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian diagnosis OBD-II (DTC code) dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, diagnosis OBD-II (DTC code) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem detonasi berbeda dari penyalaan dini (pre-ignition); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; kerangka kerja terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: AFR stoikiometri bensin ±14,7:1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan diagnosis OBD-II (DTC code) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan diagnosis OBD-II (DTC code) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang diagnosis OBD-II (DTC code) dengan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan diagnosis OBD-II (DTC code) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Pada akhir subbab, pembaca sanggup membedakan diagnosis OBD-II (DTC code) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan diagnosis OBD-II (DTC code) pada kasus nyata dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; kerangka kerja terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Pembaca dikenalkan pada kosakata pokoknya — diagnosis OBD-II (DTC code) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang diagnosis OBD-II (DTC code), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagnosis OBD-II (DTC code) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (angka oktan mengukur ketahanan bahan bakar terhadap knocking); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagnosis OBD-II (DTC code) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code)</li>
    <li>Pokok kegagalan model diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — angka oktan mengukur ketahanan bahan bakar terhadap knocking. Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem AFR stoikiometri bensin ±14,7:1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Penerapan diagnosis OBD-II (DTC code) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan diagnosis OBD-II (DTC code) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang diagnosis OBD-II (DTC code) dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagnosis OBD-II (DTC code) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code) dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; kerangka kerja terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Pertanyaan terbuka terkait diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem BSFC mengukur konsumsi bahan bakar per satuan daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagnosis OBD-II (DTC code) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (detonasi berbeda dari penyalaan dini (pre-ignition)); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Pada akhir subbab, pembaca sanggup membedakan diagnosis OBD-II (DTC code) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait diagnosis OBD-II (DTC code) dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Pembaca dikenalkan pada kosakata pokoknya — diagnosis OBD-II (DTC code) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang diagnosis OBD-II (DTC code), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem AFR stoikiometri bensin ±14,7:1 pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang diagnosis OBD-II (DTC code) untuk dipakai pada bab berikutnya, "Teknik analisis terkait etika remapping/ECU tuning". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Teknik analisis terkait etika remapping/ECU tuning</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model etika remapping/ECU tuning; Salah tafsir yang lazim mengenai etika remapping/ECU tuning; Pertanyaan terbuka terkait etika remapping/ECU tuning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait etika remapping/ECU tuning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian teknik analisis terkait etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian etika remapping/ECU tuning dalam teknik analisis terkait etika remapping/ECU tuning</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); kerangka kerja terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem AFR stoikiometri bensin ±14,7:1 diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait etika remapping/ECU tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, etika remapping/ECU tuning meletakkan bekal bagi seluruh rangkaian teknik analisis terkait etika remapping/ECU tuning. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian teknik analisis terkait etika remapping/ECU tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil etika remapping/ECU tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait etika remapping/ECU tuning</li>
    <li>Pokok kegagalan model etika remapping/ECU tuning pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Unsur istilah yang menyusunnya (etika remapping/ECU tuning) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait etika remapping/ECU tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait etika remapping/ECU tuning. Ruang subbab sebelumnya ("Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian teknik analisis terkait etika remapping/ECU tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil etika remapping/ECU tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai etika remapping/ECU tuning dalam teknik analisis terkait etika remapping/ECU tuning</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem BSFC mengukur konsumsi bahan bakar per satuan daya pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait etika remapping/ECU tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model etika remapping/ECU tuning") dan subbab berikutnya ("Pertanyaan terbuka terkait etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada etika remapping/ECU tuning rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait etika remapping/ECU tuning. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian teknik analisis terkait etika remapping/ECU tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil etika remapping/ECU tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait etika remapping/ECU tuning dalam teknik analisis terkait etika remapping/ECU tuning</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait etika remapping/ECU tuning. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai etika remapping/ECU tuning") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem BSFC mengukur konsumsi bahan bakar per satuan daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian teknik analisis terkait etika remapping/ECU tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok etika remapping/ECU tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan etika remapping/ECU tuning dalam teknik analisis terkait etika remapping/ECU tuning</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; kerangka kerja terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: AFR stoikiometri bensin ±14,7:1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait etika remapping/ECU tuning. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait etika remapping/ECU tuning") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan teknik analisis terkait etika remapping/ECU tuning dengan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada etika remapping/ECU tuning, kekeliruan khas pembaca adalah tertukar antara etika remapping/ECU tuning dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian teknik analisis terkait etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam etika remapping/ECU tuning dalam teknik analisis terkait etika remapping/ECU tuning</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem BSFC mengukur konsumsi bahan bakar per satuan daya diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait etika remapping/ECU tuning. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan etika remapping/ECU tuning") dan subbab berikutnya ("Sintesis sementara mengenai etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian teknik analisis terkait etika remapping/ECU tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok etika remapping/ECU tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai etika remapping/ECU tuning dalam teknik analisis terkait etika remapping/ECU tuning</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; kerangka kerja terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: BSFC mengukur konsumsi bahan bakar per satuan daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem AFR stoikiometri bensin ±14,7:1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait etika remapping/ECU tuning. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait etika remapping/ECU tuning untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan teknik analisis terkait etika remapping/ECU tuning dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian CAN-bus engine diagnostics tingkat pengantar dan kedudukannya dalam bab ini; Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah; Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar; Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian CAN-bus engine diagnostics tingkat pengantar dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CAN-bus engine diagnostics tingkat pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian CAN-bus engine diagnostics tingkat pengantar dalam salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; kerangka kerja terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CAN-bus engine diagnostics tingkat pengantar sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Pembaca dikenalkan pada kosakata pokoknya — CAN-bus engine diagnostics tingkat pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CAN-bus engine diagnostics tingkat pengantar diringkas oleh pakem kelompok berikut: AFR stoikiometri bensin ±14,7:1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CAN-bus engine diagnostics tingkat pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CAN-bus engine diagnostics tingkat pengantar dari awal sampai akhir: rumusan soal, penerapan pakem BSFC mengukur konsumsi bahan bakar per satuan daya pada CAN-bus engine diagnostics tingkat pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CAN-bus engine diagnostics tingkat pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CAN-bus engine diagnostics tingkat pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar. Ruang subbab berikutnya ("Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CAN-bus engine diagnostics tingkat pengantar meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar. Ke depan, hasilnya diteruskan ke "Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CAN-bus engine diagnostics tingkat pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CAN-bus engine diagnostics tingkat pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah dalam salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); kerangka kerja terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CAN-bus engine diagnostics tingkat pengantar dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Unsur istilah yang menyusunnya (CAN-bus engine diagnostics tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CAN-bus engine diagnostics tingkat pengantar bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CAN-bus engine diagnostics tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar diambil kasus yang memuat CAN-bus engine diagnostics tingkat pengantar, lalu CAN-bus engine diagnostics tingkat pengantar dikerjakan mengikuti pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CAN-bus engine diagnostics tingkat pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CAN-bus engine diagnostics tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian CAN-bus engine diagnostics tingkat pengantar dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian CAN-bus engine diagnostics tingkat pengantar dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar dengan pakem AFR stoikiometri bensin ±14,7:1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CAN-bus engine diagnostics tingkat pengantar, kekeliruan khas pembaca adalah tertukar antara CAN-bus engine diagnostics tingkat pengantar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar. Pada akhir subbab, pembaca sanggup membedakan CAN-bus engine diagnostics tingkat pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar pada subbab ini</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CAN-bus engine diagnostics tingkat pengantar dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — angka oktan mengukur ketahanan bahan bakar terhadap knocking. Unsur istilah yang menyusunnya (CAN-bus engine diagnostics tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CAN-bus engine diagnostics tingkat pengantar bertumpu pada pakem kelompok ini: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CAN-bus engine diagnostics tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar diambil kasus yang memuat CAN-bus engine diagnostics tingkat pengantar, lalu CAN-bus engine diagnostics tingkat pengantar dikerjakan mengikuti pakem AFR stoikiometri bensin ±14,7:1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CAN-bus engine diagnostics tingkat pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CAN-bus engine diagnostics tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar. Ruang subbab sebelumnya ("Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar dengan pakem BSFC mengukur konsumsi bahan bakar per satuan daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CAN-bus engine diagnostics tingkat pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar dalam salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CAN-bus engine diagnostics tingkat pengantar sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Istilah penyusunnya — CAN-bus engine diagnostics tingkat pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CAN-bus engine diagnostics tingkat pengantar diringkas oleh pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CAN-bus engine diagnostics tingkat pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CAN-bus engine diagnostics tingkat pengantar dari awal sampai akhir: rumusan soal, penerapan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking pada CAN-bus engine diagnostics tingkat pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CAN-bus engine diagnostics tingkat pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CAN-bus engine diagnostics tingkat pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar") dan subbab berikutnya ("Sejarah singkat pemahaman tentang CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CAN-bus engine diagnostics tingkat pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CAN-bus engine diagnostics tingkat pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang CAN-bus engine diagnostics tingkat pengantar dalam salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CAN-bus engine diagnostics tingkat pengantar dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — AFR stoikiometri bensin ±14,7:1. Unsur istilah yang menyusunnya (CAN-bus engine diagnostics tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CAN-bus engine diagnostics tingkat pengantar bertumpu pada pakem kelompok ini: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CAN-bus engine diagnostics tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar diambil kasus yang memuat CAN-bus engine diagnostics tingkat pengantar, lalu CAN-bus engine diagnostics tingkat pengantar dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CAN-bus engine diagnostics tingkat pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CAN-bus engine diagnostics tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan etika remapping/ECU tuning". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang CAN-bus engine diagnostics tingkat pengantar dengan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Contoh penerapan gagasan etika remapping/ECU tuning</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung etika remapping/ECU tuning; Batas keabsahan dan kegagalan model etika remapping/ECU tuning; Pertanyaan terbuka terkait etika remapping/ECU tuning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan etika remapping/ECU tuning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian contoh penerapan gagasan etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian etika remapping/ECU tuning dalam contoh penerapan gagasan etika remapping/ECU tuning</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); kerangka kerja terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Unsur istilah yang menyusunnya (etika remapping/ECU tuning) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan etika remapping/ECU tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan etika remapping/ECU tuning. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, etika remapping/ECU tuning meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan etika remapping/ECU tuning. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem AFR stoikiometri bensin ±14,7:1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian contoh penerapan gagasan etika remapping/ECU tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil etika remapping/ECU tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan etika remapping/ECU tuning</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung etika remapping/ECU tuning pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; kerangka kerja terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan etika remapping/ECU tuning. Ruang subbab sebelumnya ("Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian etika remapping/ECU tuning dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian contoh penerapan gagasan etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan etika remapping/ECU tuning</li>
    <li>Pokok kegagalan model etika remapping/ECU tuning pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); kerangka kerja terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Unsur istilah yang menyusunnya (etika remapping/ECU tuning) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan etika remapping/ECU tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan etika remapping/ECU tuning. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung etika remapping/ECU tuning") dan subbab berikutnya ("Pertanyaan terbuka terkait etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan etika remapping/ECU tuning dengan pakem AFR stoikiometri bensin ±14,7:1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian contoh penerapan gagasan etika remapping/ECU tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok etika remapping/ECU tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait etika remapping/ECU tuning dalam contoh penerapan gagasan etika remapping/ECU tuning</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Unsur istilah yang menyusunnya (etika remapping/ECU tuning) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan etika remapping/ECU tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan etika remapping/ECU tuning. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model etika remapping/ECU tuning") dan subbab berikutnya ("Sejarah singkat pemahaman tentang etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan etika remapping/ECU tuning dengan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian contoh penerapan gagasan etika remapping/ECU tuning. Pada akhir subbab, pembaca sanggup membedakan etika remapping/ECU tuning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan etika remapping/ECU tuning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang etika remapping/ECU tuning dalam contoh penerapan gagasan etika remapping/ECU tuning</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); kerangka kerja terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — BSFC mengukur konsumsi bahan bakar per satuan daya. Unsur istilah yang menyusunnya (etika remapping/ECU tuning) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan etika remapping/ECU tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: detonasi berbeda dari penyalaan dini (pre-ignition). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan etika remapping/ECU tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait etika remapping/ECU tuning") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan etika remapping/ECU tuning dengan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian contoh penerapan gagasan etika remapping/ECU tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok etika remapping/ECU tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan etika remapping/ECU tuning dalam contoh penerapan gagasan etika remapping/ECU tuning</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; dimensi hitung terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan etika remapping/ECU tuning. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang etika remapping/ECU tuning") dan subbab berikutnya ("Sintesis sementara mengenai etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem detonasi berbeda dari penyalaan dini (pre-ignition); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada etika remapping/ECU tuning rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan etika remapping/ECU tuning. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian contoh penerapan gagasan etika remapping/ECU tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil etika remapping/ECU tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai etika remapping/ECU tuning dalam contoh penerapan gagasan etika remapping/ECU tuning</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan etika remapping/ECU tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan etika remapping/ECU tuning untuk dipakai pada bab berikutnya, "Etika remapping/ECU tuning". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Etika remapping/ECU tuning</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui mekanisme etika remapping/ECU tuning langkah demi langkah; Bukti, data, dan contoh pendukung etika remapping/ECU tuning; Batas keabsahan dan kegagalan model etika remapping/ECU tuning; Teknik pengukuran yang terkait dengan etika remapping/ECU tuning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan etika remapping/ECU tuning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme etika remapping/ECU tuning langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian etika remapping/ECU tuning. Pada akhir subbab, pembaca sanggup membedakan etika remapping/ECU tuning dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam etika remapping/ECU tuning.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme etika remapping/ECU tuning langkah demi langkah dalam etika remapping/ECU tuning</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam etika remapping/ECU tuning. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, etika remapping/ECU tuning meletakkan bekal bagi seluruh rangkaian etika remapping/ECU tuning. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada etika remapping/ECU tuning rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam etika remapping/ECU tuning. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian etika remapping/ECU tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil etika remapping/ECU tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam etika remapping/ECU tuning</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung etika remapping/ECU tuning pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam etika remapping/ECU tuning. Ruang subbab sebelumnya ("Mekanisme etika remapping/ECU tuning langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme etika remapping/ECU tuning langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem BSFC mengukur konsumsi bahan bakar per satuan daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam etika remapping/ECU tuning</li>
    <li>Pokok kegagalan model etika remapping/ECU tuning pada subbab ini</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; kerangka kerja terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem detonasi berbeda dari penyalaan dini (pre-ignition) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam etika remapping/ECU tuning. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung etika remapping/ECU tuning") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan etika remapping/ECU tuning dengan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan etika remapping/ECU tuning dalam etika remapping/ECU tuning</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini etika remapping/ECU tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model etika remapping/ECU tuning") dan subbab berikutnya ("Sintesis sementara mengenai etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada etika remapping/ECU tuning ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (angka oktan mengukur ketahanan bahan bakar terhadap knocking); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian etika remapping/ECU tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok etika remapping/ECU tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai etika remapping/ECU tuning dalam etika remapping/ECU tuning</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); kerangka kerja terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — BSFC mengukur konsumsi bahan bakar per satuan daya. Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini etika remapping/ECU tuning dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal etika remapping/ECU tuning untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan etika remapping/ECU tuning dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2; Mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 langkah demi langkah; Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dimensi hitung terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Pembaca dikenalkan pada kosakata pokoknya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP: diketahui dan ditanyakan ditulis lebih dulu, pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah diterapkan pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem AFR stoikiometri bensin ±14,7:1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Pokok hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP pada subbab ini</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; kerangka kerja terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Unsur istilah yang menyusunnya (engine management system (EMS/ECU): sensor-sensor (MAF/MAP) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 bertumpu pada pakem kelompok ini: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diambil kasus yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP, lalu engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dikerjakan mengikuti pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Pengertian engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, kekeliruan khas pembaca adalah tertukar antara engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Pokok o2 langkah demi langkah pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Unsur istilah yang menyusunnya (engine management system (EMS/ECU): sensor-sensor (MAF/MAP) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 bertumpu pada pakem kelompok ini: AFR stoikiometri bensin ±14,7:1. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diambil kasus yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP, lalu engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dikerjakan mengikuti pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") dan subbab berikutnya ("Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, kekeliruan khas pembaca adalah tertukar antara engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok engine management system (EMS/ECU): sensor-sensor (MAF/MAP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); kerangka kerja terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Pembaca dikenalkan pada kosakata pokoknya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diringkas oleh pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari awal sampai akhir: rumusan soal, penerapan pakem detonasi berbeda dari penyalaan dini (pre-ignition) pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data engine management system (EMS/ECU): sensor-sensor (MAF/MAP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BSFC mengukur konsumsi bahan bakar per satuan daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok engine management system (EMS/ECU): sensor-sensor (MAF/MAP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Pembaca dikenalkan pada kosakata pokoknya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diringkas oleh pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari awal sampai akhir: rumusan soal, penerapan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data engine management system (EMS/ECU): sensor-sensor (MAF/MAP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pada akhir subbab, pembaca sanggup membedakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Istilah penyusunnya — engine management system (EMS/ECU): sensor-sensor (MAF/MAP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diringkas oleh pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari awal sampai akhir: rumusan soal, penerapan pakem detonasi berbeda dari penyalaan dini (pre-ignition) pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data engine management system (EMS/ECU): sensor-sensor (MAF/MAP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem AFR stoikiometri bensin ±14,7:1; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil engine management system (EMS/ECU): sensor-sensor (MAF/MAP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam engine management system (EMS/ECU): sensor-sensor (MAF/MAP dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Unsur istilah yang menyusunnya (engine management system (EMS/ECU): sensor-sensor (MAF/MAP) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 bertumpu pada pakem kelompok ini: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 diambil kasus yang memuat engine management system (EMS/ECU): sensor-sensor (MAF/MAP, lalu engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dikerjakan mengikuti pakem AFR stoikiometri bensin ±14,7:1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data engine management system (EMS/ECU): sensor-sensor (MAF/MAP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2" sebagai bekal masuk; tanpa bekal itu, engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 untuk dipakai pada bab berikutnya, "Model teoretis untuk diagnosis OBD-II (DTC code)". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada engine management system (EMS/ECU): sensor-sensor (MAF/MAP, O2 dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Model teoretis untuk diagnosis OBD-II (DTC code)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code); Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code); Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk diagnosis OBD-II (DTC code) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian model teoretis untuk diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian diagnosis OBD-II (DTC code) dalam model teoretis untuk diagnosis OBD-II (DTC code)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: AFR stoikiometri bensin ±14,7:1. Pembaca dikenalkan pada kosakata pokoknya — diagnosis OBD-II (DTC code) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk diagnosis OBD-II (DTC code), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk diagnosis OBD-II (DTC code). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, diagnosis OBD-II (DTC code) meletakkan bekal bagi seluruh rangkaian model teoretis untuk diagnosis OBD-II (DTC code). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem BSFC mengukur konsumsi bahan bakar per satuan daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian model teoretis untuk diagnosis OBD-II (DTC code). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai diagnosis OBD-II (DTC code) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk diagnosis OBD-II (DTC code)</li>
    <li>Pokok hubungan dasar diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; dimensi hitung terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem BSFC mengukur konsumsi bahan bakar per satuan daya pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada diagnosis OBD-II (DTC code) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk diagnosis OBD-II (DTC code). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian model teoretis untuk diagnosis OBD-II (DTC code). Pada akhir subbab, pembaca sanggup membedakan diagnosis OBD-II (DTC code) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk diagnosis OBD-II (DTC code).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk diagnosis OBD-II (DTC code)</li>
    <li>Pokok kegagalan model diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — angka oktan mengukur ketahanan bahan bakar terhadap knocking. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: BSFC mengukur konsumsi bahan bakar per satuan daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan model teoretis untuk diagnosis OBD-II (DTC code) dengan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian model teoretis untuk diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code) dalam model teoretis untuk diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: BSFC mengukur konsumsi bahan bakar per satuan daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan model teoretis untuk diagnosis OBD-II (DTC code) dengan pakem AFR stoikiometri bensin ±14,7:1; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada diagnosis OBD-II (DTC code), kekeliruan khas pembaca adalah tertukar antara diagnosis OBD-II (DTC code) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian model teoretis untuk diagnosis OBD-II (DTC code). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagnosis OBD-II (DTC code) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code) dalam model teoretis untuk diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — angka oktan mengukur ketahanan bahan bakar terhadap knocking. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: detonasi berbeda dari penyalaan dini (pre-ignition). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem AFR stoikiometri bensin ±14,7:1 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan model teoretis untuk diagnosis OBD-II (DTC code) dengan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada diagnosis OBD-II (DTC code), kekeliruan khas pembaca adalah tertukar antara diagnosis OBD-II (DTC code) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian model teoretis untuk diagnosis OBD-II (DTC code). Pada akhir subbab, pembaca sanggup membedakan diagnosis OBD-II (DTC code) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk diagnosis OBD-II (DTC code).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam diagnosis OBD-II (DTC code) dalam model teoretis untuk diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; kerangka kerja terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk diagnosis OBD-II (DTC code) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang safety implications". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Batas keabsahan uraian tentang safety implications</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian safety implications dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar safety implications; Mekanisme safety implications langkah demi langkah; Bukti, data, dan contoh pendukung safety implications. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang safety implications sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian safety implications dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian batas keabsahan uraian tentang safety implications. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai safety implications — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian safety implications dalam batas keabsahan uraian tentang safety implications</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Istilah penyusunnya — safety implications — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang safety implications. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang safety implications. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, safety implications meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang safety implications. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem detonasi berbeda dari penyalaan dini (pre-ignition); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian batas keabsahan uraian tentang safety implications. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai safety implications — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang safety implications</li>
    <li>Pokok hubungan dasar safety implications pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Pembaca dikenalkan pada kosakata pokoknya — safety implications — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang safety implications, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem BSFC mengukur konsumsi bahan bakar per satuan daya pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang safety implications. Ruang subbab sebelumnya ("Pengertian safety implications dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme safety implications langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian safety implications dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme safety implications langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada safety implications rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang safety implications. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme safety implications langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian batas keabsahan uraian tentang safety implications. Pada akhir subbab, pembaca sanggup membedakan safety implications dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang safety implications.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme safety implications langkah demi langkah dalam batas keabsahan uraian tentang safety implications</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; kerangka kerja terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah safety implications, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Pembaca dikenalkan pada kosakata pokoknya — safety implications — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang safety implications, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: AFR stoikiometri bensin ±14,7:1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks safety implications.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada safety implications, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang safety implications yang memuat safety implications: diketahui dan ditanyakan ditulis lebih dulu, pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah diterapkan pada safety implications baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada safety implications diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada safety implications, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang safety implications. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar safety implications") dan subbab berikutnya ("Bukti, data, dan contoh pendukung safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada safety implications ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (AFR stoikiometri bensin ±14,7:1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian batas keabsahan uraian tentang safety implications. Pada akhir subbab, pembaca sanggup membedakan safety implications dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang safety implications.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang safety implications</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung safety implications pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Unsur istilah yang menyusunnya (safety implications) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang safety implications umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang safety implications dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme safety implications langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme safety implications langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian batas keabsahan uraian tentang safety implications. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai safety implications — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang safety implications dalam batas keabsahan uraian tentang safety implications</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; dimensi hitung terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti safety implications sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Pembaca dikenalkan pada kosakata pokoknya — safety implications — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang safety implications, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur safety implications diringkas oleh pakem kelompok berikut: AFR stoikiometri bensin ±14,7:1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi safety implications pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus safety implications dari awal sampai akhir: rumusan soal, penerapan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 pada safety implications, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data safety implications yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang safety implications dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang safety implications. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung safety implications") dan subbab berikutnya ("Sintesis sementara mengenai safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai safety implications", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem detonasi berbeda dari penyalaan dini (pre-ignition); dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil safety implications sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai safety implications</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan safety implications secara tepat dalam rangkaian batas keabsahan uraian tentang safety implications. Pada akhir subbab, pembaca sanggup membedakan safety implications dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang safety implications.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai safety implications dalam batas keabsahan uraian tentang safety implications</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah safety implications, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Unsur istilah yang menyusunnya (safety implications) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang safety implications umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: detonasi berbeda dari penyalaan dini (pre-ignition). Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks safety implications.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada safety implications, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang safety implications yang memuat safety implications: diketahui dan ditanyakan ditulis lebih dulu, pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking diterapkan pada safety implications baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada safety implications diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada safety implications, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang safety implications dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang safety implications") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang safety implications" sebagai bekal masuk; tanpa bekal itu, safety implications kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang safety implications untuk dipakai pada bab berikutnya, "Pendalaman: etika remapping/ECU tuning". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Pendalaman: etika remapping/ECU tuning</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui besaran penentu dan hubungan dasar etika remapping/ECU tuning; Mekanisme etika remapping/ECU tuning langkah demi langkah; Bukti, data, dan contoh pendukung etika remapping/ECU tuning; Pertanyaan terbuka terkait etika remapping/ECU tuning. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: etika remapping/ECU tuning sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian pendalaman: etika remapping/ECU tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil etika remapping/ECU tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: etika remapping/ECU tuning</li>
    <li>Pokok hubungan dasar etika remapping/ECU tuning pada subbab ini</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: etika remapping/ECU tuning dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — detonasi berbeda dari penyalaan dini (pre-ignition). Pembaca dikenalkan pada kosakata pokoknya — etika remapping/ECU tuning — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: etika remapping/ECU tuning, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada etika remapping/ECU tuning bertumpu pada pakem kelompok ini: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal etika remapping/ECU tuning dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: etika remapping/ECU tuning diambil kasus yang memuat etika remapping/ECU tuning, lalu etika remapping/ECU tuning dikerjakan mengikuti pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data etika remapping/ECU tuning dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga etika remapping/ECU tuning harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: etika remapping/ECU tuning. Ruang subbab berikutnya ("Mekanisme etika remapping/ECU tuning langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, etika remapping/ECU tuning meletakkan bekal bagi seluruh rangkaian pendalaman: etika remapping/ECU tuning. Ke depan, hasilnya diteruskan ke "Mekanisme etika remapping/ECU tuning langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan pendalaman: etika remapping/ECU tuning dengan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada etika remapping/ECU tuning, kekeliruan khas pembaca adalah tertukar antara etika remapping/ECU tuning dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme etika remapping/ECU tuning langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian pendalaman: etika remapping/ECU tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil etika remapping/ECU tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme etika remapping/ECU tuning langkah demi langkah dalam pendalaman: etika remapping/ECU tuning</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Unsur istilah yang menyusunnya (etika remapping/ECU tuning) diurai lebih dulu, sebab kekeliruan pada pendalaman: etika remapping/ECU tuning umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem detonasi berbeda dari penyalaan dini (pre-ignition) pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: etika remapping/ECU tuning. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar etika remapping/ECU tuning") dan subbab berikutnya ("Bukti, data, dan contoh pendukung etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada etika remapping/ECU tuning rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: etika remapping/ECU tuning. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian pendalaman: etika remapping/ECU tuning. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai etika remapping/ECU tuning — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: etika remapping/ECU tuning</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung etika remapping/ECU tuning pada subbab ini</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; kerangka kerja terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti etika remapping/ECU tuning sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur etika remapping/ECU tuning diringkas oleh pakem kelompok berikut: AFR stoikiometri bensin ±14,7:1. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi etika remapping/ECU tuning pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus etika remapping/ECU tuning dari awal sampai akhir: rumusan soal, penerapan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking pada etika remapping/ECU tuning, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data etika remapping/ECU tuning yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang etika remapping/ECU tuning dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: etika remapping/ECU tuning. Ruang subbab sebelumnya ("Mekanisme etika remapping/ECU tuning langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme etika remapping/ECU tuning langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil etika remapping/ECU tuning sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian pendalaman: etika remapping/ECU tuning. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok etika remapping/ECU tuning tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait etika remapping/ECU tuning dalam pendalaman: etika remapping/ECU tuning</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; kerangka kerja terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: etika remapping/ECU tuning. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung etika remapping/ECU tuning") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan etika remapping/ECU tuning", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem AFR stoikiometri bensin ±14,7:1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan etika remapping/ECU tuning</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan etika remapping/ECU tuning secara tepat dalam rangkaian pendalaman: etika remapping/ECU tuning. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil etika remapping/ECU tuning dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan etika remapping/ECU tuning dalam pendalaman: etika remapping/ECU tuning</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah etika remapping/ECU tuning, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Istilah penyusunnya — etika remapping/ECU tuning — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: etika remapping/ECU tuning. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks etika remapping/ECU tuning.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada etika remapping/ECU tuning, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: etika remapping/ECU tuning yang memuat etika remapping/ECU tuning: diketahui dan ditanyakan ditulis lebih dulu, pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% diterapkan pada etika remapping/ECU tuning baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada etika remapping/ECU tuning diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada etika remapping/ECU tuning, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: etika remapping/ECU tuning. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait etika remapping/ECU tuning") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait etika remapping/ECU tuning" sebagai bekal masuk; tanpa bekal itu, etika remapping/ECU tuning kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: etika remapping/ECU tuning untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar". Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem BSFC mengukur konsumsi bahan bakar per satuan daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada etika remapping/ECU tuning ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (angka oktan mengukur ketahanan bahan bakar terhadap knocking); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui besaran penentu dan hubungan dasar CAN-bus engine diagnostics tingkat pengantar; Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah; Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar; Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CAN-bus engine diagnostics tingkat pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Pokok hubungan dasar CAN-bus engine diagnostics tingkat pengantar pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); kerangka kerja terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CAN-bus engine diagnostics tingkat pengantar, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Pembaca dikenalkan pada kosakata pokoknya — CAN-bus engine diagnostics tingkat pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CAN-bus engine diagnostics tingkat pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar yang memuat CAN-bus engine diagnostics tingkat pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem detonasi berbeda dari penyalaan dini (pre-ignition) diterapkan pada CAN-bus engine diagnostics tingkat pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CAN-bus engine diagnostics tingkat pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Ruang subbab berikutnya ("Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, CAN-bus engine diagnostics tingkat pengantar meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Ke depan, hasilnya diteruskan ke "Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada CAN-bus engine diagnostics tingkat pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil CAN-bus engine diagnostics tingkat pengantar dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CAN-bus engine diagnostics tingkat pengantar dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Unsur istilah yang menyusunnya (CAN-bus engine diagnostics tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CAN-bus engine diagnostics tingkat pengantar bertumpu pada pakem kelompok ini: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CAN-bus engine diagnostics tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar diambil kasus yang memuat CAN-bus engine diagnostics tingkat pengantar, lalu CAN-bus engine diagnostics tingkat pengantar dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CAN-bus engine diagnostics tingkat pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CAN-bus engine diagnostics tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar CAN-bus engine diagnostics tingkat pengantar") dan subbab berikutnya ("Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar dengan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada CAN-bus engine diagnostics tingkat pengantar, kekeliruan khas pembaca adalah tertukar antara CAN-bus engine diagnostics tingkat pengantar dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Pada akhir subbab, pembaca sanggup membedakan CAN-bus engine diagnostics tingkat pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar pada subbab ini</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CAN-bus engine diagnostics tingkat pengantar, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Pembaca dikenalkan pada kosakata pokoknya — CAN-bus engine diagnostics tingkat pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CAN-bus engine diagnostics tingkat pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar yang memuat CAN-bus engine diagnostics tingkat pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah diterapkan pada CAN-bus engine diagnostics tingkat pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CAN-bus engine diagnostics tingkat pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Ruang subbab sebelumnya ("Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme CAN-bus engine diagnostics tingkat pengantar langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem AFR stoikiometri bensin ±14,7:1 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CAN-bus engine diagnostics tingkat pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Pokok kegagalan model CAN-bus engine diagnostics tingkat pengantar pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CAN-bus engine diagnostics tingkat pengantar dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Unsur istilah yang menyusunnya (CAN-bus engine diagnostics tingkat pengantar) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CAN-bus engine diagnostics tingkat pengantar bertumpu pada pakem kelompok ini: BSFC mengukur konsumsi bahan bakar per satuan daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CAN-bus engine diagnostics tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar diambil kasus yang memuat CAN-bus engine diagnostics tingkat pengantar, lalu CAN-bus engine diagnostics tingkat pengantar dikerjakan mengikuti pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CAN-bus engine diagnostics tingkat pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CAN-bus engine diagnostics tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar") dan subbab berikutnya ("Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Pada akhir subbab, pembaca sanggup membedakan CAN-bus engine diagnostics tingkat pengantar dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah CAN-bus engine diagnostics tingkat pengantar, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Pembaca dikenalkan pada kosakata pokoknya — CAN-bus engine diagnostics tingkat pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: AFR stoikiometri bensin ±14,7:1. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks CAN-bus engine diagnostics tingkat pengantar.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar yang memuat CAN-bus engine diagnostics tingkat pengantar: diketahui dan ditanyakan ditulis lebih dulu, pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking diterapkan pada CAN-bus engine diagnostics tingkat pengantar baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada CAN-bus engine diagnostics tingkat pengantar diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada CAN-bus engine diagnostics tingkat pengantar, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar") dan subbab berikutnya ("Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem BSFC mengukur konsumsi bahan bakar per satuan daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada CAN-bus engine diagnostics tingkat pengantar ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (AFR stoikiometri bensin ±14,7:1); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CAN-bus engine diagnostics tingkat pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; dimensi hitung terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti CAN-bus engine diagnostics tingkat pengantar sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Pembaca dikenalkan pada kosakata pokoknya — CAN-bus engine diagnostics tingkat pengantar — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur CAN-bus engine diagnostics tingkat pengantar diringkas oleh pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi CAN-bus engine diagnostics tingkat pengantar pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus CAN-bus engine diagnostics tingkat pengantar dari awal sampai akhir: rumusan soal, penerapan pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking pada CAN-bus engine diagnostics tingkat pengantar, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data CAN-bus engine diagnostics tingkat pengantar yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang CAN-bus engine diagnostics tingkat pengantar dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar") dan subbab berikutnya ("Sintesis sementara mengenai CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai CAN-bus engine diagnostics tingkat pengantar", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem BSFC mengukur konsumsi bahan bakar per satuan daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil CAN-bus engine diagnostics tingkat pengantar sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai CAN-bus engine diagnostics tingkat pengantar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan CAN-bus engine diagnostics tingkat pengantar secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok CAN-bus engine diagnostics tingkat pengantar tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai CAN-bus engine diagnostics tingkat pengantar dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: CAN-bus engine diagnostics tingkat pengantar dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — AFR stoikiometri bensin ±14,7:1. Istilah penyusunnya — CAN-bus engine diagnostics tingkat pengantar — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada CAN-bus engine diagnostics tingkat pengantar bertumpu pada pakem kelompok ini: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal CAN-bus engine diagnostics tingkat pengantar dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar diambil kasus yang memuat CAN-bus engine diagnostics tingkat pengantar, lalu CAN-bus engine diagnostics tingkat pengantar dikerjakan mengikuti pakem detonasi berbeda dari penyalaan dini (pre-ignition) sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data CAN-bus engine diagnostics tingkat pengantar dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga CAN-bus engine diagnostics tingkat pengantar harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait CAN-bus engine diagnostics tingkat pengantar" sebagai bekal masuk; tanpa bekal itu, CAN-bus engine diagnostics tingkat pengantar kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code)". Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang CAN-bus engine diagnostics tingkat pengantar dengan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code); Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah; Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagnosis OBD-II (DTC code) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian diagnosis OBD-II (DTC code) dalam sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, diagnosis OBD-II (DTC code) meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code)</li>
    <li>Pokok hubungan dasar diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; kerangka kerja terkait: angka oktan mengukur ketahanan bahan bakar terhadap knocking</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: diagnosis OBD-II (DTC code) dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Pembaca dikenalkan pada kosakata pokoknya — diagnosis OBD-II (DTC code) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada diagnosis OBD-II (DTC code) bertumpu pada pakem kelompok ini: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal diagnosis OBD-II (DTC code) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) diambil kasus yang memuat diagnosis OBD-II (DTC code), lalu diagnosis OBD-II (DTC code) dikerjakan mengikuti pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data diagnosis OBD-II (DTC code) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga diagnosis OBD-II (DTC code) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian diagnosis OBD-II (DTC code) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) dengan pakem detonasi berbeda dari penyalaan dini (pre-ignition); menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada diagnosis OBD-II (DTC code), kekeliruan khas pembaca adalah tertukar antara diagnosis OBD-II (DTC code) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok diagnosis OBD-II (DTC code) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme diagnosis OBD-II (DTC code) langkah demi langkah dalam sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code)</li>
    <li>Kerangka: AFR stoikiometri bensin ±14,7:1; dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah diagnosis OBD-II (DTC code), dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BSFC mengukur konsumsi bahan bakar per satuan daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks diagnosis OBD-II (DTC code).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada diagnosis OBD-II (DTC code), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) yang memuat diagnosis OBD-II (DTC code): diketahui dan ditanyakan ditulis lebih dulu, pakem detonasi berbeda dari penyalaan dini (pre-ignition) diterapkan pada diagnosis OBD-II (DTC code) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada diagnosis OBD-II (DTC code) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada diagnosis OBD-II (DTC code), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada diagnosis OBD-II (DTC code) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BSFC mengukur konsumsi bahan bakar per satuan daya); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil diagnosis OBD-II (DTC code) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; kerangka kerja terkait: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Unsur istilah yang menyusunnya (diagnosis OBD-II (DTC code)) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem BSFC mengukur konsumsi bahan bakar per satuan daya pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme diagnosis OBD-II (DTC code) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model diagnosis OBD-II (DTC code)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu diagnosis OBD-II (DTC code) secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code). Pada akhir subbab, pembaca sanggup membedakan diagnosis OBD-II (DTC code) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code)</li>
    <li>Pokok kegagalan model diagnosis OBD-II (DTC code) pada subbab ini</li>
    <li>Kerangka: angka oktan mengukur ketahanan bahan bakar terhadap knocking; dimensi hitung terkait: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti diagnosis OBD-II (DTC code) sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: BSFC mengukur konsumsi bahan bakar per satuan daya. Istilah penyusunnya — diagnosis OBD-II (DTC code) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur diagnosis OBD-II (DTC code) diringkas oleh pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi diagnosis OBD-II (DTC code) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus diagnosis OBD-II (DTC code) dari awal sampai akhir: rumusan soal, penerapan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30% pada diagnosis OBD-II (DTC code), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data diagnosis OBD-II (DTC code) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang diagnosis OBD-II (DTC code) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung diagnosis OBD-II (DTC code)" sebagai bekal masuk; tanpa bekal itu, diagnosis OBD-II (DTC code) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang diagnosis OBD-II (DTC code) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping". Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil diagnosis OBD-II (DTC code) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping" (Bidang Teknik Mesin, cabang Konversi Energi dan Termofluida, kelompok Motor Bakar dan Pembakaran). Isi bab bergerak melalui penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini; Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: detonasi berbeda dari penyalaan dini (pre-ignition). Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12 pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; dimensi hitung terkait: BSFC mengukur konsumsi bahan bakar per satuan daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Motor Bakar dan Pembakaran: angka oktan mengukur ketahanan bahan bakar terhadap knocking. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem AFR stoikiometri bensin ±14,7:1 pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Konversi Energi dan Termofluida ditopang oleh pakem BSFC mengukur konsumsi bahan bakar per satuan daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: BSFC mengukur konsumsi bahan bakar per satuan daya; dimensi hitung terkait: detonasi berbeda dari penyalaan dini (pre-ignition)</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem AFR stoikiometri bensin ±14,7:1 diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem angka oktan mengukur ketahanan bahan bakar terhadap knocking dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12; dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Motor Bakar dan Pembakaran — angka oktan mengukur ketahanan bahan bakar terhadap knocking. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: detonasi berbeda dari penyalaan dini (pre-ignition). Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem BSFC mengukur konsumsi bahan bakar per satuan daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Konversi Energi dan Termofluida, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping dengan pakem efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: detonasi berbeda dari penyalaan dini (pre-ignition); dimensi hitung terkait: AFR stoikiometri bensin ±14,7:1</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Motor Bakar dan Pembakaran: efisiensi Otto ideal 1 - 1/r^(k-1); praktiknya 25-30%. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: Diesel menyala oleh kompresi; rasio 14-22 lawan Otto 8-12. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem BSFC mengukur konsumsi bahan bakar per satuan daya diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: mesin Pintar: Kontrol Mesin, OBD-II, dan Remapping. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Motor Bakar dan Pembakaran. Pada peta cabang Konversi Energi dan Termofluida, pokok ini bertumpu pada pakem tekanan efektif rata-rata mengaitkan kerja siklus dan volume langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
