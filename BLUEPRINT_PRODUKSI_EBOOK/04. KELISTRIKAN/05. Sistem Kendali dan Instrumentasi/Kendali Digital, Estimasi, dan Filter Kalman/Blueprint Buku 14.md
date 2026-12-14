<h1>Sensor Fusion: IMU, GPS, dan Barometer</h1>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> IMU (accelerometer, gyroscope, magnetometer); GPS; barometer; complementary filter vs Kalman filter; aplikasi di drone dan smartphone. TIDAK membahas GPS positioning (belum dialokasikan — kandidat buku baru)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (filter Kalman optimal secara statistik untuk derau Gaussian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: sensor Fusion: IMU, GPS, dan Barometer untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan complementary filter vs Kalman filter". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Contoh penerapan gagasan complementary filter vs Kalman filter</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme complementary filter vs Kalman filter langkah demi langkah; Bukti, data, dan contoh pendukung complementary filter vs Kalman filter; Salah tafsir yang lazim mengenai complementary filter vs Kalman filter; Pertanyaan terbuka terkait complementary filter vs Kalman filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan complementary filter vs Kalman filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme complementary filter vs Kalman filter langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian contoh penerapan gagasan complementary filter vs Kalman filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil complementary filter vs Kalman filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme complementary filter vs Kalman filter langkah demi langkah dalam contoh penerapan gagasan complementary filter vs Kalman filter</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — complementary filter vs Kalman filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan complementary filter vs Kalman filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan complementary filter vs Kalman filter. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, complementary filter vs Kalman filter meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan complementary filter vs Kalman filter. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada complementary filter vs Kalman filter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian contoh penerapan gagasan complementary filter vs Kalman filter. Pada akhir subbab, pembaca sanggup membedakan complementary filter vs Kalman filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan complementary filter vs Kalman filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan complementary filter vs Kalman filter</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung complementary filter vs Kalman filter pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Mekanisme complementary filter vs Kalman filter langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme complementary filter vs Kalman filter langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian contoh penerapan gagasan complementary filter vs Kalman filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil complementary filter vs Kalman filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai complementary filter vs Kalman filter dalam contoh penerapan gagasan complementary filter vs Kalman filter</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: complementary filter vs Kalman filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada complementary filter vs Kalman filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal complementary filter vs Kalman filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan complementary filter vs Kalman filter diambil kasus yang memuat complementary filter vs Kalman filter, lalu complementary filter vs Kalman filter dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data complementary filter vs Kalman filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga complementary filter vs Kalman filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung complementary filter vs Kalman filter") dan subbab berikutnya ("Pertanyaan terbuka terkait complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan complementary filter vs Kalman filter dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada complementary filter vs Kalman filter, kekeliruan khas pembaca adalah tertukar antara complementary filter vs Kalman filter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian contoh penerapan gagasan complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait complementary filter vs Kalman filter dalam contoh penerapan gagasan complementary filter vs Kalman filter</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") dan subbab berikutnya ("Sintesis sementara mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian contoh penerapan gagasan complementary filter vs Kalman filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai complementary filter vs Kalman filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai complementary filter vs Kalman filter dalam contoh penerapan gagasan complementary filter vs Kalman filter</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan complementary filter vs Kalman filter untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang barometer". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Batas keabsahan uraian tentang barometer</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian barometer dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung barometer; Salah tafsir yang lazim mengenai barometer; Pertanyaan terbuka terkait barometer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang barometer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian barometer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian batas keabsahan uraian tentang barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian barometer dalam batas keabsahan uraian tentang barometer</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang barometer. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, barometer meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang barometer. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian batas keabsahan uraian tentang barometer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai barometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang barometer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung barometer pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang barometer. Ruang subbab sebelumnya ("Pengertian barometer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian barometer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian batas keabsahan uraian tentang barometer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok barometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai barometer dalam batas keabsahan uraian tentang barometer</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang barometer yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang barometer. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung barometer") dan subbab berikutnya ("Pertanyaan terbuka terkait barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada barometer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian batas keabsahan uraian tentang barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait barometer dalam batas keabsahan uraian tentang barometer</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang barometer yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang barometer. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai barometer") dan subbab berikutnya ("Sejarah singkat pemahaman tentang barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian batas keabsahan uraian tentang barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang barometer dalam batas keabsahan uraian tentang barometer</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang barometer yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang barometer untuk dipakai pada bab berikutnya, "Mekanisme di balik barometer". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Mekanisme di balik barometer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian barometer dan kedudukannya dalam bab ini; Mekanisme barometer langkah demi langkah; Bukti, data, dan contoh pendukung barometer; Sejarah singkat pemahaman tentang barometer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik barometer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian barometer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian mekanisme di balik barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian barometer dalam mekanisme di balik barometer</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik barometer diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik barometer. Ruang subbab berikutnya ("Mekanisme barometer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, barometer meletakkan bekal bagi seluruh rangkaian mekanisme di balik barometer. Ke depan, hasilnya diteruskan ke "Mekanisme barometer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan mekanisme di balik barometer dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme barometer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian mekanisme di balik barometer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai barometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme barometer langkah demi langkah dalam mekanisme di balik barometer</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik barometer. Ruang subbab sebelumnya ("Pengertian barometer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian barometer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada barometer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik barometer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian mekanisme di balik barometer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok barometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik barometer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung barometer pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik barometer yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik barometer. Ruang subbab sebelumnya ("Mekanisme barometer langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme barometer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian mekanisme di balik barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang barometer dalam mekanisme di balik barometer</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik barometer. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung barometer") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian mekanisme di balik barometer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil barometer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan barometer dalam mekanisme di balik barometer</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik barometer yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik barometer. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik barometer untuk dipakai pada bab berikutnya, "Teknik analisis terkait aplikasi di drone dan smartphone". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada barometer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (diskritisasi penahan orde nol (ZOH) menjembatani analog-digital); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait aplikasi di drone dan smartphone</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian aplikasi di drone dan smartphone dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi di drone dan smartphone; Mekanisme aplikasi di drone dan smartphone langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi di drone dan smartphone sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di drone dan smartphone dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian teknik analisis terkait aplikasi di drone dan smartphone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di drone dari smartphone dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi di drone dan smartphone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di drone dalam teknik analisis terkait aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di drone dan smartphone meletakkan bekal bagi seluruh rangkaian teknik analisis terkait aplikasi di drone dan smartphone. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian teknik analisis terkait aplikasi di drone dan smartphone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di drone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait aplikasi di drone dan smartphone</li>
    <li>Pokok hubungan dasar aplikasi di drone pada subbab ini</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di drone dan smartphone dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di drone dan smartphone bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di drone dan smartphone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi di drone dan smartphone diambil kasus yang memuat aplikasi di drone, lalu aplikasi di drone dan smartphone dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di drone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di drone dan smartphone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Pengertian aplikasi di drone dan smartphone dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi di drone dan smartphone langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di drone dan smartphone dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di drone dan smartphone langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi di drone dan smartphone dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di drone dan smartphone, kekeliruan khas pembaca adalah tertukar antara aplikasi di drone dan smartphone, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi di drone dan smartphone langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian teknik analisis terkait aplikasi di drone dan smartphone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di drone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di drone dalam teknik analisis terkait aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone langkah demi langkah pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di drone dan smartphone") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di drone dan smartphone ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (filter Kalman optimal secara statistik untuk derau Gaussian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian teknik analisis terkait aplikasi di drone dan smartphone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di drone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait aplikasi di drone dan smartphone</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di drone pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di drone dan smartphone dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di drone dan smartphone bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di drone dan smartphone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi di drone dan smartphone diambil kasus yang memuat aplikasi di drone, lalu aplikasi di drone dan smartphone dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di drone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di drone dan smartphone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di drone dan smartphone langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di drone dan smartphone langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi di drone dan smartphone dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian teknik analisis terkait aplikasi di drone dan smartphone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di drone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di drone dalam teknik analisis terkait aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di drone dan smartphone dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (aplikasi di drone; smartphone) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi di drone dan smartphone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di drone dan smartphone bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di drone dan smartphone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi di drone dan smartphone diambil kasus yang memuat aplikasi di drone, lalu aplikasi di drone dan smartphone dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di drone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di drone dan smartphone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi di drone dan smartphone dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian teknik analisis terkait aplikasi di drone dan smartphone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di drone dari smartphone dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi di drone dan smartphone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di drone dalam teknik analisis terkait aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait aplikasi di drone dan smartphone untuk dipakai pada bab berikutnya, "Bukti dan data mengenai aplikasi di drone dan smartphone". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Bukti dan data mengenai aplikasi di drone dan smartphone</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme aplikasi di drone dan smartphone langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone; Penerapan aplikasi di drone dan smartphone pada kasus nyata; Pertanyaan terbuka terkait aplikasi di drone dan smartphone. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai aplikasi di drone dan smartphone sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi di drone dan smartphone langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di drone dan smartphone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di drone dari smartphone dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai aplikasi di drone dan smartphone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di drone dalam bukti dan data mengenai aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone langkah demi langkah pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di drone dan smartphone sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (aplikasi di drone; smartphone) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi di drone dan smartphone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di drone dan smartphone diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di drone dan smartphone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di drone dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada aplikasi di drone dan smartphone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di drone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di drone dan smartphone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di drone dan smartphone meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai aplikasi di drone dan smartphone. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di drone dan smartphone sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di drone dan smartphone rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi di drone dan smartphone. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di drone dan smartphone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di drone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai aplikasi di drone dan smartphone</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di drone pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Mekanisme aplikasi di drone dan smartphone langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi di drone dan smartphone pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di drone dan smartphone langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di drone dan smartphone pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di drone dan smartphone pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di drone dan smartphone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di drone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di drone dalam bukti dan data mengenai aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di drone dan smartphone sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di drone dan smartphone diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di drone dan smartphone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di drone dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada aplikasi di drone dan smartphone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di drone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di drone dan smartphone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di drone dan smartphone sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di drone dan smartphone rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai aplikasi di drone dan smartphone. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di drone dan smartphone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di drone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di drone dalam bukti dan data mengenai aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di drone dan smartphone dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di drone dan smartphone bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di drone dan smartphone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di drone dan smartphone diambil kasus yang memuat aplikasi di drone, lalu aplikasi di drone dan smartphone dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di drone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di drone dan smartphone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi di drone dan smartphone pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di drone dan smartphone pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di drone dan smartphone dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian bukti dan data mengenai aplikasi di drone dan smartphone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di drone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di drone dalam bukti dan data mengenai aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di drone dan smartphone dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (aplikasi di drone; smartphone) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai aplikasi di drone dan smartphone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di drone dan smartphone bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di drone dan smartphone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai aplikasi di drone dan smartphone diambil kasus yang memuat aplikasi di drone, lalu aplikasi di drone dan smartphone dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di drone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di drone dan smartphone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai aplikasi di drone dan smartphone untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang barometer". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai aplikasi di drone dan smartphone dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di drone dan smartphone, kekeliruan khas pembaca adalah tertukar antara aplikasi di drone dan smartphone, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sejarah perkembangan pemahaman tentang barometer</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian barometer dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar barometer; Mekanisme barometer langkah demi langkah; Penerapan barometer pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang barometer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian barometer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian barometer dalam sejarah perkembangan pemahaman tentang barometer</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang barometer yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang barometer. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, barometer meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang barometer. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang barometer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil barometer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang barometer</li>
    <li>Pokok hubungan dasar barometer pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang barometer. Ruang subbab sebelumnya ("Pengertian barometer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme barometer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian barometer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme barometer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada barometer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang barometer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme barometer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme barometer langkah demi langkah dalam sejarah perkembangan pemahaman tentang barometer</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang barometer diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar barometer") dan subbab berikutnya ("Penerapan barometer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan barometer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang barometer dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada barometer, kekeliruan khas pembaca adalah tertukar antara barometer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan barometer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang barometer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai barometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan barometer pada kasus nyata dalam sejarah perkembangan pemahaman tentang barometer</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang barometer. Ruang subbab sebelumnya ("Mekanisme barometer langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme barometer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada barometer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang barometer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem filter Kalman optimal secara statistik untuk derau Gaussian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang barometer</li>
    <li>Pokok kegagalan model barometer pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang barometer diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang barometer. Ruang subbab sebelumnya ("Penerapan barometer pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan barometer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang barometer dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang barometer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil barometer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan barometer dalam sejarah perkembangan pemahaman tentang barometer</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang barometer diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang barometer. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang barometer untuk dipakai pada bab berikutnya, "Studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang barometer dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada barometer, kekeliruan khas pembaca adalah tertukar antara barometer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui bukti, data, dan contoh pendukung IMU (accelerometer, gyroscope, magnetometer); Penerapan IMU (accelerometer, gyroscope, magnetometer) pada kasus nyata; Salah tafsir yang lazim mengenai IMU (accelerometer, gyroscope, magnetometer); Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung IMU (accelerometer, gyroscope, magnetometer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IMU (accelerometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung IMU (accelerometer pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IMU (accelerometer, gyroscope, magnetometer), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — IMU (accelerometer; gyroscope; magnetometer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IMU (accelerometer, gyroscope, magnetometer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IMU (accelerometer, gyroscope, magnetometer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata yang memuat IMU (accelerometer: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada IMU (accelerometer, gyroscope, magnetometer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IMU (accelerometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IMU (accelerometer, gyroscope, magnetometer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan IMU (accelerometer, gyroscope, magnetometer) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IMU (accelerometer, gyroscope, magnetometer) meletakkan bekal bagi seluruh rangkaian studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan IMU (accelerometer, gyroscope, magnetometer) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan IMU (accelerometer, gyroscope, magnetometer) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan IMU (accelerometer dari gyroscope dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan IMU (accelerometer dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata</li>
    <li>Pokok gyroscope pada subbab ini</li>
    <li>Pokok magnetometer) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IMU (accelerometer, gyroscope, magnetometer) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (IMU (accelerometer; gyroscope; magnetometer)) diurai lebih dulu, sebab kekeliruan pada studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IMU (accelerometer, gyroscope, magnetometer) diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IMU (accelerometer, gyroscope, magnetometer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IMU (accelerometer dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada IMU (accelerometer, gyroscope, magnetometer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IMU (accelerometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IMU (accelerometer, gyroscope, magnetometer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung IMU (accelerometer, gyroscope, magnetometer)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai IMU (accelerometer, gyroscope, magnetometer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung IMU (accelerometer, gyroscope, magnetometer)" sebagai bekal masuk; tanpa bekal itu, IMU (accelerometer, gyroscope, magnetometer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai IMU (accelerometer, gyroscope, magnetometer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IMU (accelerometer, gyroscope, magnetometer) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada IMU (accelerometer, gyroscope, magnetometer) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai IMU (accelerometer, gyroscope, magnetometer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IMU (accelerometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai IMU (accelerometer dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata</li>
    <li>Pokok gyroscope pada subbab ini</li>
    <li>Pokok magnetometer) pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti IMU (accelerometer, gyroscope, magnetometer) sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — IMU (accelerometer; gyroscope; magnetometer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur IMU (accelerometer, gyroscope, magnetometer) diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi IMU (accelerometer, gyroscope, magnetometer) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus IMU (accelerometer dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada IMU (accelerometer, gyroscope, magnetometer), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data IMU (accelerometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang IMU (accelerometer, gyroscope, magnetometer) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan IMU (accelerometer, gyroscope, magnetometer) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan IMU (accelerometer, gyroscope, magnetometer) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, IMU (accelerometer, gyroscope, magnetometer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil IMU (accelerometer, gyroscope, magnetometer) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada IMU (accelerometer, gyroscope, magnetometer) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem dualitas: desain pengamat cermin desain kendali, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IMU (accelerometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait IMU (accelerometer dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata</li>
    <li>Pokok gyroscope pada subbab ini</li>
    <li>Pokok magnetometer) pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IMU (accelerometer, gyroscope, magnetometer), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — IMU (accelerometer; gyroscope; magnetometer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IMU (accelerometer, gyroscope, magnetometer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IMU (accelerometer, gyroscope, magnetometer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata yang memuat IMU (accelerometer: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada IMU (accelerometer, gyroscope, magnetometer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IMU (accelerometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IMU (accelerometer, gyroscope, magnetometer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai IMU (accelerometer, gyroscope, magnetometer)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang IMU (accelerometer, gyroscope, magnetometer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai IMU (accelerometer, gyroscope, magnetometer)" sebagai bekal masuk; tanpa bekal itu, IMU (accelerometer, gyroscope, magnetometer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang IMU (accelerometer, gyroscope, magnetometer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang IMU (accelerometer, gyroscope, magnetometer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IMU (accelerometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang IMU (accelerometer dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata</li>
    <li>Pokok gyroscope pada subbab ini</li>
    <li>Pokok magnetometer) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IMU (accelerometer, gyroscope, magnetometer), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — IMU (accelerometer; gyroscope; magnetometer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IMU (accelerometer, gyroscope, magnetometer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IMU (accelerometer, gyroscope, magnetometer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata yang memuat IMU (accelerometer: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada IMU (accelerometer, gyroscope, magnetometer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IMU (accelerometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IMU (accelerometer, gyroscope, magnetometer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam IMU (accelerometer, gyroscope, magnetometer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer)" sebagai bekal masuk; tanpa bekal itu, IMU (accelerometer, gyroscope, magnetometer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam IMU (accelerometer, gyroscope, magnetometer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam IMU (accelerometer, gyroscope, magnetometer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IMU (accelerometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam IMU (accelerometer dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata</li>
    <li>Pokok gyroscope pada subbab ini</li>
    <li>Pokok magnetometer) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IMU (accelerometer, gyroscope, magnetometer) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — IMU (accelerometer; gyroscope; magnetometer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IMU (accelerometer, gyroscope, magnetometer) bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IMU (accelerometer, gyroscope, magnetometer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata diambil kasus yang memuat IMU (accelerometer, lalu IMU (accelerometer, gyroscope, magnetometer) dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IMU (accelerometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IMU (accelerometer, gyroscope, magnetometer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang IMU (accelerometer, gyroscope, magnetometer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang IMU (accelerometer, gyroscope, magnetometer)" sebagai bekal masuk; tanpa bekal itu, IMU (accelerometer, gyroscope, magnetometer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata untuk dipakai pada bab berikutnya, "Teknik analisis terkait barometer". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: IMU (accelerometer, gyroscope, magnetometer) pada sistem nyata dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teknik analisis terkait barometer</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian barometer dan kedudukannya dalam bab ini; Mekanisme barometer langkah demi langkah; Bukti, data, dan contoh pendukung barometer; Penerapan barometer pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait barometer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian barometer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian teknik analisis terkait barometer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok barometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian barometer dalam teknik analisis terkait barometer</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait barometer yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait barometer. Ruang subbab berikutnya ("Mekanisme barometer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, barometer meletakkan bekal bagi seluruh rangkaian teknik analisis terkait barometer. Ke depan, hasilnya diteruskan ke "Mekanisme barometer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme barometer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian teknik analisis terkait barometer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai barometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme barometer langkah demi langkah dalam teknik analisis terkait barometer</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait barometer diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait barometer. Ruang subbab sebelumnya ("Pengertian barometer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian barometer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait barometer dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada barometer, kekeliruan khas pembaca adalah tertukar antara barometer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian teknik analisis terkait barometer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil barometer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait barometer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung barometer pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme barometer langkah demi langkah") dan subbab berikutnya ("Penerapan barometer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme barometer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan barometer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan barometer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian teknik analisis terkait barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan barometer pada kasus nyata dalam teknik analisis terkait barometer</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung barometer") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada barometer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait barometer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem pengamat Luenberger menempatkan kutub estimasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian teknik analisis terkait barometer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok barometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam barometer dalam teknik analisis terkait barometer</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait barometer. Ruang subbab sebelumnya ("Penerapan barometer pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan barometer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian teknik analisis terkait barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai barometer dalam teknik analisis terkait barometer</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait barometer. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait barometer untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang barometer". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Salah tafsir yang lazim tentang barometer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar barometer; Bukti, data, dan contoh pendukung barometer; Penerapan barometer pada kasus nyata; Batas keabsahan dan kegagalan model barometer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang barometer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian salah tafsir yang lazim tentang barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang barometer</li>
    <li>Pokok hubungan dasar barometer pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang barometer. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, barometer meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang barometer. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada barometer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang barometer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian salah tafsir yang lazim tentang barometer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok barometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang barometer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung barometer pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang barometer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar barometer") dan subbab berikutnya ("Penerapan barometer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan barometer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan barometer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian salah tafsir yang lazim tentang barometer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil barometer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan barometer pada kasus nyata dalam salah tafsir yang lazim tentang barometer</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem filter Kalman optimal secara statistik untuk derau Gaussian pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang barometer. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung barometer") dan subbab berikutnya ("Batas keabsahan dan kegagalan model barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada barometer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang barometer. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian salah tafsir yang lazim tentang barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang barometer</li>
    <li>Pokok kegagalan model barometer pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan barometer pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan barometer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian salah tafsir yang lazim tentang barometer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai barometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam barometer dalam salah tafsir yang lazim tentang barometer</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang barometer untuk dipakai pada bab berikutnya, "Pendalaman: complementary filter vs Kalman filter". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pendalaman: complementary filter vs Kalman filter</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui bukti, data, dan contoh pendukung complementary filter vs Kalman filter; Penerapan complementary filter vs Kalman filter pada kasus nyata; Batas keabsahan dan kegagalan model complementary filter vs Kalman filter; Salah tafsir yang lazim mengenai complementary filter vs Kalman filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: complementary filter vs Kalman filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pendalaman: complementary filter vs Kalman filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil complementary filter vs Kalman filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: complementary filter vs Kalman filter</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung complementary filter vs Kalman filter pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: complementary filter vs Kalman filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada complementary filter vs Kalman filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal complementary filter vs Kalman filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: complementary filter vs Kalman filter diambil kasus yang memuat complementary filter vs Kalman filter, lalu complementary filter vs Kalman filter dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data complementary filter vs Kalman filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga complementary filter vs Kalman filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: complementary filter vs Kalman filter. Ruang subbab berikutnya ("Penerapan complementary filter vs Kalman filter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, complementary filter vs Kalman filter meletakkan bekal bagi seluruh rangkaian pendalaman: complementary filter vs Kalman filter. Ke depan, hasilnya diteruskan ke "Penerapan complementary filter vs Kalman filter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pendalaman: complementary filter vs Kalman filter dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan complementary filter vs Kalman filter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pendalaman: complementary filter vs Kalman filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil complementary filter vs Kalman filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan complementary filter vs Kalman filter pada kasus nyata dalam pendalaman: complementary filter vs Kalman filter</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada pendalaman: complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung complementary filter vs Kalman filter") dan subbab berikutnya ("Batas keabsahan dan kegagalan model complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada complementary filter vs Kalman filter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pendalaman: complementary filter vs Kalman filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai complementary filter vs Kalman filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: complementary filter vs Kalman filter</li>
    <li>Pokok kegagalan model complementary filter vs Kalman filter pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Penerapan complementary filter vs Kalman filter pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan complementary filter vs Kalman filter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pendalaman: complementary filter vs Kalman filter. Pada akhir subbab, pembaca sanggup membedakan complementary filter vs Kalman filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: complementary filter vs Kalman filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai complementary filter vs Kalman filter dalam pendalaman: complementary filter vs Kalman filter</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — complementary filter vs Kalman filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: complementary filter vs Kalman filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model complementary filter vs Kalman filter") dan subbab berikutnya ("Sejarah singkat pemahaman tentang complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada complementary filter vs Kalman filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: complementary filter vs Kalman filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pendalaman: complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang complementary filter vs Kalman filter dalam pendalaman: complementary filter vs Kalman filter</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada pendalaman: complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pendalaman: complementary filter vs Kalman filter. Pada akhir subbab, pembaca sanggup membedakan complementary filter vs Kalman filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: complementary filter vs Kalman filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan complementary filter vs Kalman filter dalam pendalaman: complementary filter vs Kalman filter</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — complementary filter vs Kalman filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: complementary filter vs Kalman filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang complementary filter vs Kalman filter") dan subbab berikutnya ("Sintesis sementara mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada complementary filter vs Kalman filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: complementary filter vs Kalman filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pendalaman: complementary filter vs Kalman filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil complementary filter vs Kalman filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai complementary filter vs Kalman filter dalam pendalaman: complementary filter vs Kalman filter</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada pendalaman: complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: complementary filter vs Kalman filter untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui penerapan aplikasi di drone dan smartphone pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone; Pertanyaan terbuka terkait aplikasi di drone dan smartphone; Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan aplikasi di drone dan smartphone pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di drone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di drone dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada kasus nyata pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di drone dan smartphone meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di drone dan smartphone ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di drone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di drone dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Penerapan aplikasi di drone dan smartphone pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di drone dan smartphone pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di drone dan smartphone ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di drone dari smartphone dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di drone dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di drone dan smartphone sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di drone dan smartphone diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di drone dan smartphone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di drone dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada aplikasi di drone dan smartphone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di drone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di drone dan smartphone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di drone dan smartphone sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di drone dari smartphone dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di drone dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (aplikasi di drone; smartphone) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di drone dan smartphone") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di drone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di drone dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di drone dan smartphone sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (aplikasi di drone; smartphone) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di drone dan smartphone diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di drone dan smartphone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di drone dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada aplikasi di drone dan smartphone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di drone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di drone dan smartphone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di drone dan smartphone sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di drone dan smartphone rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di drone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di drone dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di drone dan smartphone sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di drone dan smartphone diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di drone dan smartphone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di drone dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada aplikasi di drone dan smartphone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di drone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di drone dan smartphone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi di drone dan smartphone untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer)". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di drone dan smartphone sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian IMU (accelerometer, gyroscope, magnetometer) dan kedudukannya dalam bab ini; Mekanisme IMU (accelerometer, gyroscope, magnetometer) langkah demi langkah; Bukti, data, dan contoh pendukung IMU (accelerometer, gyroscope, magnetometer); Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian IMU (accelerometer, gyroscope, magnetometer) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IMU (accelerometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian IMU (accelerometer dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer)</li>
    <li>Pokok gyroscope pada subbab ini</li>
    <li>Pokok magnetometer) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IMU (accelerometer, gyroscope, magnetometer) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — IMU (accelerometer; gyroscope; magnetometer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IMU (accelerometer, gyroscope, magnetometer) bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IMU (accelerometer, gyroscope, magnetometer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) diambil kasus yang memuat IMU (accelerometer, lalu IMU (accelerometer, gyroscope, magnetometer) dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IMU (accelerometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IMU (accelerometer, gyroscope, magnetometer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Ruang subbab berikutnya ("Mekanisme IMU (accelerometer, gyroscope, magnetometer) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, IMU (accelerometer, gyroscope, magnetometer) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Ke depan, hasilnya diteruskan ke "Mekanisme IMU (accelerometer, gyroscope, magnetometer) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme IMU (accelerometer, gyroscope, magnetometer) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IMU (accelerometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme IMU (accelerometer dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer)</li>
    <li>Pokok gyroscope pada subbab ini</li>
    <li>Pokok magnetometer) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IMU (accelerometer, gyroscope, magnetometer), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (IMU (accelerometer; gyroscope; magnetometer)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IMU (accelerometer, gyroscope, magnetometer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IMU (accelerometer, gyroscope, magnetometer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) yang memuat IMU (accelerometer: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada IMU (accelerometer, gyroscope, magnetometer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IMU (accelerometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IMU (accelerometer, gyroscope, magnetometer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Ruang subbab sebelumnya ("Pengertian IMU (accelerometer, gyroscope, magnetometer) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung IMU (accelerometer, gyroscope, magnetometer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian IMU (accelerometer, gyroscope, magnetometer) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, IMU (accelerometer, gyroscope, magnetometer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung IMU (accelerometer, gyroscope, magnetometer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada IMU (accelerometer, gyroscope, magnetometer) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung IMU (accelerometer, gyroscope, magnetometer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IMU (accelerometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung IMU (accelerometer pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IMU (accelerometer, gyroscope, magnetometer) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — IMU (accelerometer; gyroscope; magnetometer) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IMU (accelerometer, gyroscope, magnetometer) bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IMU (accelerometer, gyroscope, magnetometer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) diambil kasus yang memuat IMU (accelerometer, lalu IMU (accelerometer, gyroscope, magnetometer) dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IMU (accelerometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IMU (accelerometer, gyroscope, magnetometer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme IMU (accelerometer, gyroscope, magnetometer) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme IMU (accelerometer, gyroscope, magnetometer) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, IMU (accelerometer, gyroscope, magnetometer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai IMU (accelerometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait IMU (accelerometer dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer)</li>
    <li>Pokok gyroscope pada subbab ini</li>
    <li>Pokok magnetometer) pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IMU (accelerometer, gyroscope, magnetometer) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — IMU (accelerometer; gyroscope; magnetometer) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IMU (accelerometer, gyroscope, magnetometer) bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IMU (accelerometer, gyroscope, magnetometer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) diambil kasus yang memuat IMU (accelerometer, lalu IMU (accelerometer, gyroscope, magnetometer) dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IMU (accelerometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IMU (accelerometer, gyroscope, magnetometer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung IMU (accelerometer, gyroscope, magnetometer)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang IMU (accelerometer, gyroscope, magnetometer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung IMU (accelerometer, gyroscope, magnetometer)" sebagai bekal masuk; tanpa bekal itu, IMU (accelerometer, gyroscope, magnetometer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang IMU (accelerometer, gyroscope, magnetometer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang IMU (accelerometer, gyroscope, magnetometer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok IMU (accelerometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang IMU (accelerometer dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer)</li>
    <li>Pokok gyroscope pada subbab ini</li>
    <li>Pokok magnetometer) pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah IMU (accelerometer, gyroscope, magnetometer), dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (IMU (accelerometer; gyroscope; magnetometer)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks IMU (accelerometer, gyroscope, magnetometer).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada IMU (accelerometer, gyroscope, magnetometer), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) yang memuat IMU (accelerometer: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada IMU (accelerometer, gyroscope, magnetometer) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada IMU (accelerometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada IMU (accelerometer, gyroscope, magnetometer), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer)") dan subbab berikutnya ("Sintesis sementara mengenai IMU (accelerometer, gyroscope, magnetometer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait IMU (accelerometer, gyroscope, magnetometer)" sebagai bekal masuk; tanpa bekal itu, IMU (accelerometer, gyroscope, magnetometer) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai IMU (accelerometer, gyroscope, magnetometer)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai IMU (accelerometer, gyroscope, magnetometer)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan IMU (accelerometer, gyroscope, magnetometer) secara tepat dalam rangkaian pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Pada akhir subbab, pembaca sanggup membedakan IMU (accelerometer dari gyroscope dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai IMU (accelerometer dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer)</li>
    <li>Pokok gyroscope pada subbab ini</li>
    <li>Pokok magnetometer) pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: IMU (accelerometer, gyroscope, magnetometer) dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (IMU (accelerometer; gyroscope; magnetometer)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada IMU (accelerometer, gyroscope, magnetometer) bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal IMU (accelerometer, gyroscope, magnetometer) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) diambil kasus yang memuat IMU (accelerometer, lalu IMU (accelerometer, gyroscope, magnetometer) dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data IMU (accelerometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga IMU (accelerometer, gyroscope, magnetometer) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang IMU (accelerometer, gyroscope, magnetometer)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang IMU (accelerometer, gyroscope, magnetometer)" sebagai bekal masuk; tanpa bekal itu, IMU (accelerometer, gyroscope, magnetometer) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) untuk dipakai pada bab berikutnya, "Aplikasi di drone dan smartphone". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar IMU (accelerometer, gyroscope, magnetometer) dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Aplikasi di drone dan smartphone</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui penerapan aplikasi di drone dan smartphone pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone; Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone; Pertanyaan terbuka terkait aplikasi di drone dan smartphone. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi di drone dan smartphone sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan aplikasi di drone dan smartphone pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian aplikasi di drone dan smartphone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di drone dari smartphone dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di drone dan smartphone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di drone dalam aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada kasus nyata pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di drone dan smartphone dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di drone dan smartphone bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di drone dan smartphone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di drone dan smartphone diambil kasus yang memuat aplikasi di drone, lalu aplikasi di drone dan smartphone dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di drone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di drone dan smartphone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di drone dan smartphone meletakkan bekal bagi seluruh rangkaian aplikasi di drone dan smartphone. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan aplikasi di drone dan smartphone dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di drone dan smartphone, kekeliruan khas pembaca adalah tertukar antara aplikasi di drone dan smartphone, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian aplikasi di drone dan smartphone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di drone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam aplikasi di drone dan smartphone</li>
    <li>Pokok kegagalan model aplikasi di drone pada subbab ini</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Penerapan aplikasi di drone dan smartphone pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di drone dan smartphone pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian aplikasi di drone dan smartphone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di drone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di drone dalam aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (aplikasi di drone; smartphone) diurai lebih dulu, sebab kekeliruan pada aplikasi di drone dan smartphone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di drone dan smartphone ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian aplikasi di drone dan smartphone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di drone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di drone dalam aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (aplikasi di drone; smartphone) diurai lebih dulu, sebab kekeliruan pada aplikasi di drone dan smartphone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian aplikasi di drone dan smartphone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di drone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di drone dalam aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di drone dan smartphone sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (aplikasi di drone; smartphone) diurai lebih dulu, sebab kekeliruan pada aplikasi di drone dan smartphone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di drone dan smartphone diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di drone dan smartphone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di drone dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada aplikasi di drone dan smartphone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di drone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di drone dan smartphone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di drone dan smartphone") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di drone dan smartphone sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian aplikasi di drone dan smartphone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di drone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di drone dalam aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di drone dan smartphone dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di drone dan smartphone bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di drone dan smartphone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di drone dan smartphone diambil kasus yang memuat aplikasi di drone, lalu aplikasi di drone dan smartphone dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di drone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di drone dan smartphone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan aplikasi di drone dan smartphone dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian aplikasi di drone dan smartphone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di drone dari smartphone dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di drone dan smartphone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di drone dalam aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di drone dan smartphone dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (aplikasi di drone; smartphone) diurai lebih dulu, sebab kekeliruan pada aplikasi di drone dan smartphone umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di drone dan smartphone bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di drone dan smartphone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi di drone dan smartphone diambil kasus yang memuat aplikasi di drone, lalu aplikasi di drone dan smartphone dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di drone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di drone dan smartphone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi di drone dan smartphone untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami barometer". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan aplikasi di drone dan smartphone dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Perbandingan pendekatan dalam memahami barometer</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian barometer dan kedudukannya dalam bab ini; Mekanisme barometer langkah demi langkah; Sejarah singkat pemahaman tentang barometer; Teknik pengukuran yang terkait dengan barometer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami barometer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian barometer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian perbandingan pendekatan dalam memahami barometer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil barometer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian barometer dalam perbandingan pendekatan dalam memahami barometer</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami barometer diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami barometer. Ruang subbab berikutnya ("Mekanisme barometer langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, barometer meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami barometer. Ke depan, hasilnya diteruskan ke "Mekanisme barometer langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami barometer dengan pakem gain Kalman tunak menyederhanakan implementasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme barometer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian perbandingan pendekatan dalam memahami barometer. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami barometer.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme barometer langkah demi langkah dalam perbandingan pendekatan dalam memahami barometer</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami barometer yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami barometer. Ruang subbab sebelumnya ("Pengertian barometer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian barometer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada barometer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (pengamat Luenberger menempatkan kutub estimasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian perbandingan pendekatan dalam memahami barometer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai barometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang barometer dalam perbandingan pendekatan dalam memahami barometer</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami barometer. Ruang subbab sebelumnya ("Mekanisme barometer langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme barometer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem gain Kalman tunak menyederhanakan implementasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian perbandingan pendekatan dalam memahami barometer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai barometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan barometer dalam perbandingan pendekatan dalam memahami barometer</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami barometer. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami barometer yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami barometer. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang barometer") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada barometer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian perbandingan pendekatan dalam memahami barometer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok barometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam barometer dalam perbandingan pendekatan dalam memahami barometer</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami barometer diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami barometer. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami barometer untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami barometer dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian aplikasi di drone dan smartphone dan kedudukannya dalam bab ini; Mekanisme aplikasi di drone dan smartphone langkah demi langkah; Penerapan aplikasi di drone dan smartphone pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di drone dan smartphone dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di drone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di drone dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di drone dan smartphone dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di drone dan smartphone bertumpu pada pakem kelompok ini: filter Kalman optimal secara statistik untuk derau Gaussian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di drone dan smartphone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone diambil kasus yang memuat aplikasi di drone, lalu aplikasi di drone dan smartphone dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di drone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di drone dan smartphone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi di drone dan smartphone langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di drone dan smartphone meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di drone dan smartphone langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di drone dan smartphone langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di drone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di drone dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone langkah demi langkah pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Pengertian aplikasi di drone dan smartphone dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di drone dan smartphone pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di drone dan smartphone dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di drone dan smartphone pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di drone dan smartphone ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di drone dan smartphone pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di drone dari smartphone dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di drone dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di drone dan smartphone sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di drone dan smartphone diringkas oleh pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di drone dan smartphone pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di drone dari awal sampai akhir: rumusan soal, penerapan pakem gain Kalman tunak menyederhanakan implementasi pada aplikasi di drone dan smartphone, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di drone yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di drone dan smartphone dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Mekanisme aplikasi di drone dan smartphone langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di drone dan smartphone langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di drone dan smartphone sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di drone dan smartphone rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di drone — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone</li>
    <li>Pokok kegagalan model aplikasi di drone pada subbab ini</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem filter Kalman optimal secara statistik untuk derau Gaussian diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Penerapan aplikasi di drone dan smartphone pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di drone dan smartphone pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di drone tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di drone dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di drone dan smartphone dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — dualitas: desain pengamat cermin desain kendali. Istilah penyusunnya — aplikasi di drone; smartphone — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di drone dan smartphone bertumpu pada pakem kelompok ini: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di drone dan smartphone dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone diambil kasus yang memuat aplikasi di drone, lalu aplikasi di drone dan smartphone dikerjakan mengikuti pakem filter Kalman optimal secara statistik untuk derau Gaussian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di drone dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di drone dan smartphone harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di drone dan smartphone, kekeliruan khas pembaca adalah tertukar antara aplikasi di drone dan smartphone, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Pada akhir subbab, pembaca sanggup membedakan aplikasi di drone dari smartphone dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di drone dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi di drone dan smartphone</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di drone dan smartphone secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di drone dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di drone dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone</li>
    <li>Pokok smartphone pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di drone dan smartphone, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di drone; smartphone — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di drone dan smartphone.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di drone dan smartphone, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone yang memuat aplikasi di drone: diketahui dan ditanyakan ditulis lebih dulu, pakem pengamat Luenberger menempatkan kutub estimasi diterapkan pada aplikasi di drone dan smartphone baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di drone diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di drone dan smartphone, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di drone dan smartphone") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di drone dan smartphone" sebagai bekal masuk; tanpa bekal itu, aplikasi di drone dan smartphone kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang aplikasi di drone dan smartphone untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem gain Kalman tunak menyederhanakan implementasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar complementary filter vs Kalman filter; Penerapan complementary filter vs Kalman filter pada kasus nyata; Salah tafsir yang lazim mengenai complementary filter vs Kalman filter; Pertanyaan terbuka terkait complementary filter vs Kalman filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai complementary filter vs Kalman filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter</li>
    <li>Pokok hubungan dasar complementary filter vs Kalman filter pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan complementary filter vs Kalman filter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, complementary filter vs Kalman filter meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Ke depan, hasilnya diteruskan ke "Penerapan complementary filter vs Kalman filter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada complementary filter vs Kalman filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan complementary filter vs Kalman filter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai complementary filter vs Kalman filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan complementary filter vs Kalman filter pada kasus nyata dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar complementary filter vs Kalman filter") dan subbab berikutnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada complementary filter vs Kalman filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai complementary filter vs Kalman filter dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — complementary filter vs Kalman filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Penerapan complementary filter vs Kalman filter pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan complementary filter vs Kalman filter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada complementary filter vs Kalman filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai complementary filter vs Kalman filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait complementary filter vs Kalman filter dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: complementary filter vs Kalman filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada complementary filter vs Kalman filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal complementary filter vs Kalman filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter diambil kasus yang memuat complementary filter vs Kalman filter, lalu complementary filter vs Kalman filter dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data complementary filter vs Kalman filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga complementary filter vs Kalman filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") dan subbab berikutnya ("Sejarah singkat pemahaman tentang complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang complementary filter vs Kalman filter dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait complementary filter vs Kalman filter") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai complementary filter vs Kalman filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang complementary filter vs Kalman filter") dan subbab berikutnya ("Sintesis sementara mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Pada akhir subbab, pembaca sanggup membedakan complementary filter vs Kalman filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai complementary filter vs Kalman filter dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: complementary filter vs Kalman filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada complementary filter vs Kalman filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal complementary filter vs Kalman filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter diambil kasus yang memuat complementary filter vs Kalman filter, lalu complementary filter vs Kalman filter dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data complementary filter vs Kalman filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga complementary filter vs Kalman filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter untuk dipakai pada bab berikutnya, "Teknik analisis terkait complementary filter vs Kalman filter". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang complementary filter vs Kalman filter dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Teknik analisis terkait complementary filter vs Kalman filter</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar complementary filter vs Kalman filter; Bukti, data, dan contoh pendukung complementary filter vs Kalman filter; Salah tafsir yang lazim mengenai complementary filter vs Kalman filter; Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait complementary filter vs Kalman filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian teknik analisis terkait complementary filter vs Kalman filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil complementary filter vs Kalman filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait complementary filter vs Kalman filter</li>
    <li>Pokok hubungan dasar complementary filter vs Kalman filter pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, complementary filter vs Kalman filter meletakkan bekal bagi seluruh rangkaian teknik analisis terkait complementary filter vs Kalman filter. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada complementary filter vs Kalman filter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian teknik analisis terkait complementary filter vs Kalman filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil complementary filter vs Kalman filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait complementary filter vs Kalman filter</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung complementary filter vs Kalman filter pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: complementary filter vs Kalman filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada complementary filter vs Kalman filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal complementary filter vs Kalman filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait complementary filter vs Kalman filter diambil kasus yang memuat complementary filter vs Kalman filter, lalu complementary filter vs Kalman filter dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data complementary filter vs Kalman filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga complementary filter vs Kalman filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar complementary filter vs Kalman filter") dan subbab berikutnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan teknik analisis terkait complementary filter vs Kalman filter dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian teknik analisis terkait complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai complementary filter vs Kalman filter dalam teknik analisis terkait complementary filter vs Kalman filter</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung complementary filter vs Kalman filter") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada complementary filter vs Kalman filter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian teknik analisis terkait complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter dalam teknik analisis terkait complementary filter vs Kalman filter</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") dan subbab berikutnya ("Sintesis sementara mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian teknik analisis terkait complementary filter vs Kalman filter. Pada akhir subbab, pembaca sanggup membedakan complementary filter vs Kalman filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait complementary filter vs Kalman filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai complementary filter vs Kalman filter dalam teknik analisis terkait complementary filter vs Kalman filter</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait complementary filter vs Kalman filter untuk dipakai pada bab berikutnya, "Keterkaitan barometer dengan bahasan lain di buku ini". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Keterkaitan barometer dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui mekanisme barometer langkah demi langkah; Penerapan barometer pada kasus nyata; Batas keabsahan dan kegagalan model barometer; Pertanyaan terbuka terkait barometer. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan barometer dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme barometer langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian keterkaitan barometer dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan barometer dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme barometer langkah demi langkah dalam keterkaitan barometer dengan bahasan lain di buku ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: dualitas: desain pengamat cermin desain kendali. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada keterkaitan barometer dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan barometer dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan barometer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, barometer meletakkan bekal bagi seluruh rangkaian keterkaitan barometer dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Penerapan barometer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem pengamat Luenberger menempatkan kutub estimasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada barometer rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan barometer dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan barometer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian keterkaitan barometer dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok barometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan barometer pada kasus nyata dalam keterkaitan barometer dengan bahasan lain di buku ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada keterkaitan barometer dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan barometer dengan bahasan lain di buku ini yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan barometer dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme barometer langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme barometer langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada barometer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kutub diskrit stabil di dalam lingkaran satuan bidang-z); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian keterkaitan barometer dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan barometer dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan barometer dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model barometer pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan barometer dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan barometer dengan bahasan lain di buku ini diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan barometer dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan barometer pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan barometer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan barometer dengan bahasan lain di buku ini dengan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian keterkaitan barometer dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai barometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait barometer dalam keterkaitan barometer dengan bahasan lain di buku ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan barometer dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan barometer dengan bahasan lain di buku ini diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan barometer dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model barometer") dan subbab berikutnya ("Sintesis sementara mengenai barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan keterkaitan barometer dengan bahasan lain di buku ini dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian keterkaitan barometer dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok barometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai barometer dalam keterkaitan barometer dengan bahasan lain di buku ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan barometer dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan barometer dengan bahasan lain di buku ini yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan barometer dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan barometer dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Studi kasus: barometer pada sistem nyata". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi kasus: barometer pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian barometer dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar barometer; Bukti, data, dan contoh pendukung barometer; Penerapan barometer pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: barometer pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian barometer dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian studi kasus: barometer pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil barometer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian barometer dalam studi kasus: barometer pada sistem nyata</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada studi kasus: barometer pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: barometer pada sistem nyata diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: barometer pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, barometer meletakkan bekal bagi seluruh rangkaian studi kasus: barometer pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: barometer pada sistem nyata dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian studi kasus: barometer pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: barometer pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: barometer pada sistem nyata</li>
    <li>Pokok hubungan dasar barometer pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: barometer dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: barometer pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada barometer bertumpu pada pakem kelompok ini: pengamat Luenberger menempatkan kutub estimasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal barometer dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: barometer pada sistem nyata diambil kasus yang memuat barometer, lalu barometer dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data barometer dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga barometer harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: barometer pada sistem nyata. Ruang subbab sebelumnya ("Pengertian barometer dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian barometer dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan studi kasus: barometer pada sistem nyata dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada barometer, kekeliruan khas pembaca adalah tertukar antara barometer dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian studi kasus: barometer pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil barometer dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: barometer pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung barometer pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: barometer pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: barometer pada sistem nyata yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: barometer pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar barometer") dan subbab berikutnya ("Penerapan barometer pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan barometer pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan barometer pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian studi kasus: barometer pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai barometer — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan barometer pada kasus nyata dalam studi kasus: barometer pada sistem nyata</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah barometer, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: kutub diskrit stabil di dalam lingkaran satuan bidang-z. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: barometer pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks barometer.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada barometer, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: barometer pada sistem nyata yang memuat barometer: diketahui dan ditanyakan ditulis lebih dulu, pakem gain Kalman tunak menyederhanakan implementasi diterapkan pada barometer baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada barometer diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada barometer, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: barometer pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung barometer") dan subbab berikutnya ("Pertanyaan terbuka terkait barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada barometer ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (filter Kalman optimal secara statistik untuk derau Gaussian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian studi kasus: barometer pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: barometer pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait barometer dalam studi kasus: barometer pada sistem nyata</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Istilah penyusunnya — barometer — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: barometer pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: pengamat Luenberger menempatkan kutub estimasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: barometer pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan barometer pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan barometer pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian studi kasus: barometer pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan barometer dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: barometer pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang barometer dalam studi kasus: barometer pada sistem nyata</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (barometer) diurai lebih dulu, sebab kekeliruan pada studi kasus: barometer pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: barometer pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait barometer") dan subbab berikutnya ("Sintesis sementara mengenai barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai barometer", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem filter Kalman optimal secara statistik untuk derau Gaussian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai barometer</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan barometer secara tepat dalam rangkaian studi kasus: barometer pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok barometer tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai barometer dalam studi kasus: barometer pada sistem nyata</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti barometer sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Pembaca dikenalkan pada kosakata pokoknya — barometer — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: barometer pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur barometer diringkas oleh pakem kelompok berikut: filter Kalman optimal secara statistik untuk derau Gaussian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi barometer pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus barometer dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada barometer, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data barometer yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang barometer dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: barometer pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang barometer") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang barometer" sebagai bekal masuk; tanpa bekal itu, barometer kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: barometer pada sistem nyata untuk dipakai pada bab berikutnya, "Model teoretis untuk complementary filter vs Kalman filter". Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil barometer sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Model teoretis untuk complementary filter vs Kalman filter</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar complementary filter vs Kalman filter; Penerapan complementary filter vs Kalman filter pada kasus nyata; Batas keabsahan dan kegagalan model complementary filter vs Kalman filter; Salah tafsir yang lazim mengenai complementary filter vs Kalman filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk complementary filter vs Kalman filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian model teoretis untuk complementary filter vs Kalman filter. Pada akhir subbab, pembaca sanggup membedakan complementary filter vs Kalman filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk complementary filter vs Kalman filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk complementary filter vs Kalman filter</li>
    <li>Pokok hubungan dasar complementary filter vs Kalman filter pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: complementary filter vs Kalman filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada complementary filter vs Kalman filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal complementary filter vs Kalman filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk complementary filter vs Kalman filter diambil kasus yang memuat complementary filter vs Kalman filter, lalu complementary filter vs Kalman filter dikerjakan mengikuti pakem dualitas: desain pengamat cermin desain kendali sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data complementary filter vs Kalman filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga complementary filter vs Kalman filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan complementary filter vs Kalman filter pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, complementary filter vs Kalman filter meletakkan bekal bagi seluruh rangkaian model teoretis untuk complementary filter vs Kalman filter. Ke depan, hasilnya diteruskan ke "Penerapan complementary filter vs Kalman filter pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk complementary filter vs Kalman filter dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada complementary filter vs Kalman filter, kekeliruan khas pembaca adalah tertukar antara complementary filter vs Kalman filter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan complementary filter vs Kalman filter pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian model teoretis untuk complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan complementary filter vs Kalman filter pada kasus nyata dalam model teoretis untuk complementary filter vs Kalman filter</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar complementary filter vs Kalman filter") dan subbab berikutnya ("Batas keabsahan dan kegagalan model complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem dualitas: desain pengamat cermin desain kendali dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada complementary filter vs Kalman filter ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain Kalman tunak menyederhanakan implementasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian model teoretis untuk complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk complementary filter vs Kalman filter</li>
    <li>Pokok kegagalan model complementary filter vs Kalman filter pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — complementary filter vs Kalman filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk complementary filter vs Kalman filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Penerapan complementary filter vs Kalman filter pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan complementary filter vs Kalman filter pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian model teoretis untuk complementary filter vs Kalman filter. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil complementary filter vs Kalman filter dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai complementary filter vs Kalman filter dalam model teoretis untuk complementary filter vs Kalman filter</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; dimensi hitung terkait: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model complementary filter vs Kalman filter") dan subbab berikutnya ("Pertanyaan terbuka terkait complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada complementary filter vs Kalman filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk complementary filter vs Kalman filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian model teoretis untuk complementary filter vs Kalman filter. Pada akhir subbab, pembaca sanggup membedakan complementary filter vs Kalman filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk complementary filter vs Kalman filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait complementary filter vs Kalman filter dalam model teoretis untuk complementary filter vs Kalman filter</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") dan subbab berikutnya ("Sejarah singkat pemahaman tentang complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian model teoretis untuk complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang complementary filter vs Kalman filter dalam model teoretis untuk complementary filter vs Kalman filter</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: complementary filter vs Kalman filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada complementary filter vs Kalman filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal complementary filter vs Kalman filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk complementary filter vs Kalman filter diambil kasus yang memuat complementary filter vs Kalman filter, lalu complementary filter vs Kalman filter dikerjakan mengikuti pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data complementary filter vs Kalman filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga complementary filter vs Kalman filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait complementary filter vs Kalman filter") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk complementary filter vs Kalman filter dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian model teoretis untuk complementary filter vs Kalman filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai complementary filter vs Kalman filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan complementary filter vs Kalman filter dalam model teoretis untuk complementary filter vs Kalman filter</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; dimensi hitung terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: complementary filter vs Kalman filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — complementary filter vs Kalman filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk complementary filter vs Kalman filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada complementary filter vs Kalman filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal complementary filter vs Kalman filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk complementary filter vs Kalman filter diambil kasus yang memuat complementary filter vs Kalman filter, lalu complementary filter vs Kalman filter dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data complementary filter vs Kalman filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga complementary filter vs Kalman filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk complementary filter vs Kalman filter untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar complementary filter vs Kalman filter". Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan model teoretis untuk complementary filter vs Kalman filter dengan pakem dualitas: desain pengamat cermin desain kendali; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada complementary filter vs Kalman filter, kekeliruan khas pembaca adalah tertukar antara complementary filter vs Kalman filter dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Pertanyaan terbuka seputar complementary filter vs Kalman filter</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui pengertian complementary filter vs Kalman filter dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model complementary filter vs Kalman filter; Salah tafsir yang lazim mengenai complementary filter vs Kalman filter; Pertanyaan terbuka terkait complementary filter vs Kalman filter. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar complementary filter vs Kalman filter sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian complementary filter vs Kalman filter dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pertanyaan terbuka seputar complementary filter vs Kalman filter. Pada akhir subbab, pembaca sanggup membedakan complementary filter vs Kalman filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar complementary filter vs Kalman filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian complementary filter vs Kalman filter dalam pertanyaan terbuka seputar complementary filter vs Kalman filter</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; kerangka kerja terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Istilah penyusunnya — complementary filter vs Kalman filter — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar complementary filter vs Kalman filter. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem pengamat Luenberger menempatkan kutub estimasi pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar complementary filter vs Kalman filter. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, complementary filter vs Kalman filter meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar complementary filter vs Kalman filter. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem dualitas: desain pengamat cermin desain kendali; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pertanyaan terbuka seputar complementary filter vs Kalman filter. Pada akhir subbab, pembaca sanggup membedakan complementary filter vs Kalman filter dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar complementary filter vs Kalman filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar complementary filter vs Kalman filter</li>
    <li>Pokok kegagalan model complementary filter vs Kalman filter pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: complementary filter vs Kalman filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada complementary filter vs Kalman filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal complementary filter vs Kalman filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar complementary filter vs Kalman filter diambil kasus yang memuat complementary filter vs Kalman filter, lalu complementary filter vs Kalman filter dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data complementary filter vs Kalman filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga complementary filter vs Kalman filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Pengertian complementary filter vs Kalman filter dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian complementary filter vs Kalman filter dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar complementary filter vs Kalman filter dengan pakem pengamat Luenberger menempatkan kutub estimasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pertanyaan terbuka seputar complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai complementary filter vs Kalman filter dalam pertanyaan terbuka seputar complementary filter vs Kalman filter</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model complementary filter vs Kalman filter") dan subbab berikutnya ("Pertanyaan terbuka terkait complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada complementary filter vs Kalman filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar complementary filter vs Kalman filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pertanyaan terbuka seputar complementary filter vs Kalman filter. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai complementary filter vs Kalman filter — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait complementary filter vs Kalman filter dalam pertanyaan terbuka seputar complementary filter vs Kalman filter</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: gain Kalman tunak menyederhanakan implementasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: complementary filter vs Kalman filter dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — filter Kalman optimal secara statistik untuk derau Gaussian. Unsur istilah yang menyusunnya (complementary filter vs Kalman filter) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar complementary filter vs Kalman filter umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada complementary filter vs Kalman filter bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal complementary filter vs Kalman filter dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar complementary filter vs Kalman filter diambil kasus yang memuat complementary filter vs Kalman filter, lalu complementary filter vs Kalman filter dikerjakan mengikuti pakem pengamat Luenberger menempatkan kutub estimasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data complementary filter vs Kalman filter dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga complementary filter vs Kalman filter harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai complementary filter vs Kalman filter") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar complementary filter vs Kalman filter dengan pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pertanyaan terbuka seputar complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan complementary filter vs Kalman filter dalam pertanyaan terbuka seputar complementary filter vs Kalman filter</li>
    <li>Kerangka: dualitas: desain pengamat cermin desain kendali; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti complementary filter vs Kalman filter sebagaimana dirumuskan pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — complementary filter vs Kalman filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar complementary filter vs Kalman filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur complementary filter vs Kalman filter diringkas oleh pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi complementary filter vs Kalman filter pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus complementary filter vs Kalman filter dari awal sampai akhir: rumusan soal, penerapan pakem dualitas: desain pengamat cermin desain kendali pada complementary filter vs Kalman filter, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data complementary filter vs Kalman filter yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang complementary filter vs Kalman filter dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar complementary filter vs Kalman filter dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait complementary filter vs Kalman filter") dan subbab berikutnya ("Sintesis sementara mengenai complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai complementary filter vs Kalman filter", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Sistem Kendali dan Instrumentasi ditopang oleh pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil complementary filter vs Kalman filter sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada complementary filter vs Kalman filter rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar complementary filter vs Kalman filter. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain Kalman tunak menyederhanakan implementasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai complementary filter vs Kalman filter</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan complementary filter vs Kalman filter secara tepat dalam rangkaian pertanyaan terbuka seputar complementary filter vs Kalman filter. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok complementary filter vs Kalman filter tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai complementary filter vs Kalman filter dalam pertanyaan terbuka seputar complementary filter vs Kalman filter</li>
    <li>Kerangka: filter Kalman optimal secara statistik untuk derau Gaussian; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah complementary filter vs Kalman filter, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: filter Kalman optimal secara statistik untuk derau Gaussian. Pembaca dikenalkan pada kosakata pokoknya — complementary filter vs Kalman filter — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar complementary filter vs Kalman filter, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain Kalman tunak menyederhanakan implementasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks complementary filter vs Kalman filter.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada complementary filter vs Kalman filter, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar complementary filter vs Kalman filter yang memuat complementary filter vs Kalman filter: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada complementary filter vs Kalman filter baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada complementary filter vs Kalman filter diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada complementary filter vs Kalman filter, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar complementary filter vs Kalman filter. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan complementary filter vs Kalman filter" sebagai bekal masuk; tanpa bekal itu, complementary filter vs Kalman filter kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar complementary filter vs Kalman filter untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer". Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem kutub diskrit stabil di dalam lingkaran satuan bidang-z dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Sensor Fusion: IMU, GPS, dan Barometer" (Bidang Kelistrikan, cabang Sistem Kendali dan Instrumentasi, kelompok Kendali Digital, Estimasi, dan Filter Kalman). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: dualitas: desain pengamat cermin desain kendali</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: dualitas: desain pengamat cermin desain kendali. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem pengamat Luenberger menempatkan kutub estimasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (dualitas: desain pengamat cermin desain kendali); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: pengamat Luenberger menempatkan kutub estimasi; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — pengamat Luenberger menempatkan kutub estimasi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: gain Kalman tunak menyederhanakan implementasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem diskritisasi penahan orde nol (ZOH) menjembatani analog-digital sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: gain Kalman tunak menyederhanakan implementasi; kerangka kerja terkait: pengamat Luenberger menempatkan kutub estimasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman: gain Kalman tunak menyederhanakan implementasi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem dualitas: desain pengamat cermin desain kendali diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Sistem Kendali dan Instrumentasi, pokok ini bertumpu pada pakem filter Kalman optimal secara statistik untuk derau Gaussian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kutub diskrit stabil di dalam lingkaran satuan bidang-z; kerangka kerja terkait: filter Kalman optimal secara statistik untuk derau Gaussian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: diskritisasi penahan orde nol (ZOH) menjembatani analog-digital; dimensi hitung terkait: kutub diskrit stabil di dalam lingkaran satuan bidang-z</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Kendali Digital, Estimasi, dan Filter Kalman — kutub diskrit stabil di dalam lingkaran satuan bidang-z. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: dualitas: desain pengamat cermin desain kendali. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem gain Kalman tunak menyederhanakan implementasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Kendali Digital, Estimasi, dan Filter Kalman. Dalam susunan cabang Sistem Kendali dan Instrumentasi, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: sensor Fusion: IMU, GPS, dan Barometer dengan pakem filter Kalman optimal secara statistik untuk derau Gaussian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
