<h1>Komputasi Numerik untuk Elektromagnetik: FDTD</h1>

<h2>Daftar Bab Buku 28</h2>

<p><strong>Batas Cakupan:</strong> Finite-Difference Time-Domain (FDTD); Yee cell; absorbing boundary (PML); aplikasi di EMP dan scattering. TIDAK membahas MoM/FEM (dibahas di Buku 25, rumpun Simulasi Rangkaian dan Komputasi Elektromagnetik)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini; Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok kegagalan model peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: komputasi Numerik untuk Elektromagnetik: FDTD untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD)". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung finite-Difference Time-Domain (FDTD); Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata; Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite-Difference Time-Domain (FDTD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian finite-Difference Time-Domain (FDTD) dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite-Difference Time-Domain (FDTD) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — finite-Difference Time-Domain (FDTD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite-Difference Time-Domain (FDTD) bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite-Difference Time-Domain (FDTD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) diambil kasus yang memuat finite-Difference Time-Domain (FDTD), lalu finite-Difference Time-Domain (FDTD) dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite-Difference Time-Domain (FDTD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite-Difference Time-Domain (FDTD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, finite-Difference Time-Domain (FDTD) meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite-Difference Time-Domain (FDTD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung finite-Difference Time-Domain (FDTD) pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite-Difference Time-Domain (FDTD) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite-Difference Time-Domain (FDTD) bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite-Difference Time-Domain (FDTD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) diambil kasus yang memuat finite-Difference Time-Domain (FDTD), lalu finite-Difference Time-Domain (FDTD) dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite-Difference Time-Domain (FDTD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite-Difference Time-Domain (FDTD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Pada akhir subbab, pembaca sanggup membedakan finite-Difference Time-Domain (FDTD) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite-Difference Time-Domain (FDTD) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — finite-Difference Time-Domain (FDTD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite-Difference Time-Domain (FDTD) diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite-Difference Time-Domain (FDTD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite-Difference Time-Domain (FDTD) dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada finite-Difference Time-Domain (FDTD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite-Difference Time-Domain (FDTD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite-Difference Time-Domain (FDTD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung finite-Difference Time-Domain (FDTD)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite-Difference Time-Domain (FDTD) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada finite-Difference Time-Domain (FDTD) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite-Difference Time-Domain (FDTD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD) dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite-Difference Time-Domain (FDTD), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — finite-Difference Time-Domain (FDTD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite-Difference Time-Domain (FDTD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite-Difference Time-Domain (FDTD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) yang memuat finite-Difference Time-Domain (FDTD): diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada finite-Difference Time-Domain (FDTD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite-Difference Time-Domain (FDTD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite-Difference Time-Domain (FDTD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada finite-Difference Time-Domain (FDTD) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite-Difference Time-Domain (FDTD) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD) dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite-Difference Time-Domain (FDTD), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — finite-Difference Time-Domain (FDTD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite-Difference Time-Domain (FDTD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite-Difference Time-Domain (FDTD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) yang memuat finite-Difference Time-Domain (FDTD): diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada finite-Difference Time-Domain (FDTD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite-Difference Time-Domain (FDTD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite-Difference Time-Domain (FDTD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite-Difference Time-Domain (FDTD) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan finite-Difference Time-Domain (FDTD) dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite-Difference Time-Domain (FDTD) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — finite-Difference Time-Domain (FDTD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite-Difference Time-Domain (FDTD) bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite-Difference Time-Domain (FDTD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) diambil kasus yang memuat finite-Difference Time-Domain (FDTD), lalu finite-Difference Time-Domain (FDTD) dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite-Difference Time-Domain (FDTD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite-Difference Time-Domain (FDTD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada finite-Difference Time-Domain (FDTD), kekeliruan khas pembaca adalah tertukar antara finite-Difference Time-Domain (FDTD) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite-Difference Time-Domain (FDTD) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD) dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite-Difference Time-Domain (FDTD) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — finite-Difference Time-Domain (FDTD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite-Difference Time-Domain (FDTD) diringkas oleh pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite-Difference Time-Domain (FDTD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite-Difference Time-Domain (FDTD) dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada finite-Difference Time-Domain (FDTD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite-Difference Time-Domain (FDTD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite-Difference Time-Domain (FDTD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami finite-Difference Time-Domain (FDTD) untuk dipakai pada bab berikutnya, "Keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite-Difference Time-Domain (FDTD) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar finite-Difference Time-Domain (FDTD); Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD); Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan finite-Difference Time-Domain (FDTD) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian finite-Difference Time-Domain (FDTD) dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite-Difference Time-Domain (FDTD), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite-Difference Time-Domain (FDTD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite-Difference Time-Domain (FDTD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini yang memuat finite-Difference Time-Domain (FDTD): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada finite-Difference Time-Domain (FDTD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite-Difference Time-Domain (FDTD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite-Difference Time-Domain (FDTD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, finite-Difference Time-Domain (FDTD) meletakkan bekal bagi seluruh rangkaian keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan finite-Difference Time-Domain (FDTD) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar finite-Difference Time-Domain (FDTD) pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite-Difference Time-Domain (FDTD) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite-Difference Time-Domain (FDTD) diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite-Difference Time-Domain (FDTD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite-Difference Time-Domain (FDTD) dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada finite-Difference Time-Domain (FDTD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite-Difference Time-Domain (FDTD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite-Difference Time-Domain (FDTD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite-Difference Time-Domain (FDTD) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada finite-Difference Time-Domain (FDTD) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SPICE menganalisis DC, AC, dan transien rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan finite-Difference Time-Domain (FDTD) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model finite-Difference Time-Domain (FDTD) pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite-Difference Time-Domain (FDTD) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — finite-Difference Time-Domain (FDTD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite-Difference Time-Domain (FDTD) bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite-Difference Time-Domain (FDTD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini diambil kasus yang memuat finite-Difference Time-Domain (FDTD), lalu finite-Difference Time-Domain (FDTD) dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite-Difference Time-Domain (FDTD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite-Difference Time-Domain (FDTD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar finite-Difference Time-Domain (FDTD)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite-Difference Time-Domain (FDTD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD) dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite-Difference Time-Domain (FDTD), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite-Difference Time-Domain (FDTD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite-Difference Time-Domain (FDTD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini yang memuat finite-Difference Time-Domain (FDTD): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada finite-Difference Time-Domain (FDTD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite-Difference Time-Domain (FDTD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite-Difference Time-Domain (FDTD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD)") dan subbab berikutnya ("Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada finite-Difference Time-Domain (FDTD) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kopling FDTD-SPICE menangani elemen nonlinear); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite-Difference Time-Domain (FDTD) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD) dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite-Difference Time-Domain (FDTD), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite-Difference Time-Domain (FDTD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite-Difference Time-Domain (FDTD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini yang memuat finite-Difference Time-Domain (FDTD): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada finite-Difference Time-Domain (FDTD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite-Difference Time-Domain (FDTD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite-Difference Time-Domain (FDTD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite-Difference Time-Domain (FDTD) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD) dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite-Difference Time-Domain (FDTD) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — finite-Difference Time-Domain (FDTD) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite-Difference Time-Domain (FDTD) bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite-Difference Time-Domain (FDTD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini diambil kasus yang memuat finite-Difference Time-Domain (FDTD), lalu finite-Difference Time-Domain (FDTD) dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite-Difference Time-Domain (FDTD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite-Difference Time-Domain (FDTD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan keterkaitan finite-Difference Time-Domain (FDTD) dengan bahasan lain di buku ini dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini; Mekanisme aplikasi di EMP dan scattering langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering; Penerapan aplikasi di EMP dan scattering pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di EMP dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Ruang subbab berikutnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di EMP dan scattering meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di EMP dan scattering langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di EMP dan scattering langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di EMP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di EMP dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering</li>
    <li>Pokok scattering langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di EMP dan scattering rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di EMP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di EMP pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di EMP dan scattering dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di EMP dan scattering bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di EMP dan scattering dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering diambil kasus yang memuat aplikasi di EMP, lalu aplikasi di EMP dan scattering dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di EMP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di EMP dan scattering harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi di EMP dan scattering pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di EMP dan scattering langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di EMP dan scattering pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi di EMP dan scattering pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di EMP dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada kasus nyata pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di EMP dan scattering rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di EMP dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di EMP dan scattering dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di EMP dan scattering bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di EMP dan scattering dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering diambil kasus yang memuat aplikasi di EMP, lalu aplikasi di EMP dan scattering dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di EMP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di EMP dan scattering harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Penerapan aplikasi di EMP dan scattering pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di EMP dan scattering pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di EMP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di EMP dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang aplikasi di EMP dan scattering untuk dipakai pada bab berikutnya, "Teknik analisis terkait aplikasi di EMP dan scattering". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Teknik analisis terkait aplikasi di EMP dan scattering</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering; Penerapan aplikasi di EMP dan scattering pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi di EMP dan scattering sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian teknik analisis terkait aplikasi di EMP dan scattering. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di EMP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di EMP dalam teknik analisis terkait aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi di EMP dan scattering umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi di EMP dan scattering. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di EMP dan scattering meletakkan bekal bagi seluruh rangkaian teknik analisis terkait aplikasi di EMP dan scattering. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian teknik analisis terkait aplikasi di EMP dan scattering. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi di EMP dan scattering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait aplikasi di EMP dan scattering</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di EMP pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di EMP dan scattering pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di EMP dan scattering pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di EMP dan scattering pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian teknik analisis terkait aplikasi di EMP dan scattering. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di EMP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di EMP dalam teknik analisis terkait aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada kasus nyata pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di EMP dan scattering dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di EMP dan scattering bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di EMP dan scattering dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi di EMP dan scattering diambil kasus yang memuat aplikasi di EMP, lalu aplikasi di EMP dan scattering dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di EMP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di EMP dan scattering harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi di EMP dan scattering dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di EMP dan scattering, kekeliruan khas pembaca adalah tertukar antara aplikasi di EMP dan scattering, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian teknik analisis terkait aplikasi di EMP dan scattering. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi di EMP dan scattering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di EMP dalam teknik analisis terkait aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Penerapan aplikasi di EMP dan scattering pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di EMP dan scattering pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di EMP dan scattering rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait aplikasi di EMP dan scattering. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SPICE menganalisis DC, AC, dan transien rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian teknik analisis terkait aplikasi di EMP dan scattering. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di EMP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di EMP dalam teknik analisis terkait aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi di EMP dan scattering umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian teknik analisis terkait aplikasi di EMP dan scattering. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di EMP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di EMP dalam teknik analisis terkait aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait aplikasi di EMP dan scattering untuk dipakai pada bab berikutnya, "Teknik analisis terkait absorbing boundary (PML)". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Teknik analisis terkait absorbing boundary (PML)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian absorbing boundary (PML) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar absorbing boundary (PML); Penerapan absorbing boundary (PML) pada kasus nyata; Batas keabsahan dan kegagalan model absorbing boundary (PML). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait absorbing boundary (PML) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian absorbing boundary (PML) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian teknik analisis terkait absorbing boundary (PML). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil absorbing boundary (PML) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian absorbing boundary (PML) dalam teknik analisis terkait absorbing boundary (PML)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti absorbing boundary (PML) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur absorbing boundary (PML) diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi absorbing boundary (PML) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus absorbing boundary (PML) dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada absorbing boundary (PML), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data absorbing boundary (PML) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang absorbing boundary (PML) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait absorbing boundary (PML) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, absorbing boundary (PML) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait absorbing boundary (PML). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil absorbing boundary (PML) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian teknik analisis terkait absorbing boundary (PML). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok absorbing boundary (PML) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam teknik analisis terkait absorbing boundary (PML)</li>
    <li>Pokok hubungan dasar absorbing boundary (PML) pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah absorbing boundary (PML), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks absorbing boundary (PML).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada absorbing boundary (PML), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait absorbing boundary (PML) yang memuat absorbing boundary (PML): diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada absorbing boundary (PML) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada absorbing boundary (PML) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada absorbing boundary (PML), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait absorbing boundary (PML) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian absorbing boundary (PML) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan absorbing boundary (PML) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian absorbing boundary (PML) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan absorbing boundary (PML) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada absorbing boundary (PML) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan absorbing boundary (PML) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian teknik analisis terkait absorbing boundary (PML). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok absorbing boundary (PML) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan absorbing boundary (PML) pada kasus nyata dalam teknik analisis terkait absorbing boundary (PML)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah absorbing boundary (PML), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — absorbing boundary (PML) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait absorbing boundary (PML). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks absorbing boundary (PML).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada absorbing boundary (PML), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait absorbing boundary (PML) yang memuat absorbing boundary (PML): diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada absorbing boundary (PML) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada absorbing boundary (PML) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada absorbing boundary (PML), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait absorbing boundary (PML). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar absorbing boundary (PML)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada absorbing boundary (PML) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (model perangkat SPICE tersedia langsung dari pustaka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian teknik analisis terkait absorbing boundary (PML). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai absorbing boundary (PML) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait absorbing boundary (PML)</li>
    <li>Pokok kegagalan model absorbing boundary (PML) pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: absorbing boundary (PML) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — absorbing boundary (PML) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait absorbing boundary (PML). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada absorbing boundary (PML) bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal absorbing boundary (PML) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait absorbing boundary (PML) diambil kasus yang memuat absorbing boundary (PML), lalu absorbing boundary (PML) dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data absorbing boundary (PML) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga absorbing boundary (PML) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait absorbing boundary (PML). Ruang subbab sebelumnya ("Penerapan absorbing boundary (PML) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan absorbing boundary (PML) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan teknik analisis terkait absorbing boundary (PML) dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian teknik analisis terkait absorbing boundary (PML). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai absorbing boundary (PML) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait absorbing boundary (PML) dalam teknik analisis terkait absorbing boundary (PML)</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: absorbing boundary (PML) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada absorbing boundary (PML) bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal absorbing boundary (PML) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait absorbing boundary (PML) diambil kasus yang memuat absorbing boundary (PML), lalu absorbing boundary (PML) dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data absorbing boundary (PML) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga absorbing boundary (PML) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait absorbing boundary (PML) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model absorbing boundary (PML)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan teknik analisis terkait absorbing boundary (PML) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian teknik analisis terkait absorbing boundary (PML). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai absorbing boundary (PML) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam absorbing boundary (PML) dalam teknik analisis terkait absorbing boundary (PML)</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: absorbing boundary (PML) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada absorbing boundary (PML) bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal absorbing boundary (PML) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait absorbing boundary (PML) diambil kasus yang memuat absorbing boundary (PML), lalu absorbing boundary (PML) dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data absorbing boundary (PML) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga absorbing boundary (PML) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait absorbing boundary (PML). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait absorbing boundary (PML) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan finite-Difference Time-Domain (FDTD)". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan teknik analisis terkait absorbing boundary (PML) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Contoh penerapan gagasan finite-Difference Time-Domain (FDTD)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD); Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD); Sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan finite-Difference Time-Domain (FDTD) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian contoh penerapan gagasan finite-Difference Time-Domain (FDTD). Pada akhir subbab, pembaca sanggup membedakan finite-Difference Time-Domain (FDTD) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan finite-Difference Time-Domain (FDTD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian finite-Difference Time-Domain (FDTD) dalam contoh penerapan gagasan finite-Difference Time-Domain (FDTD)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite-Difference Time-Domain (FDTD) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — finite-Difference Time-Domain (FDTD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan finite-Difference Time-Domain (FDTD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite-Difference Time-Domain (FDTD) bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite-Difference Time-Domain (FDTD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan finite-Difference Time-Domain (FDTD) diambil kasus yang memuat finite-Difference Time-Domain (FDTD), lalu finite-Difference Time-Domain (FDTD) dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite-Difference Time-Domain (FDTD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite-Difference Time-Domain (FDTD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan finite-Difference Time-Domain (FDTD) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, finite-Difference Time-Domain (FDTD) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan finite-Difference Time-Domain (FDTD). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan finite-Difference Time-Domain (FDTD) dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian contoh penerapan gagasan finite-Difference Time-Domain (FDTD). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite-Difference Time-Domain (FDTD) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan finite-Difference Time-Domain (FDTD)</li>
    <li>Pokok kegagalan model finite-Difference Time-Domain (FDTD) pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite-Difference Time-Domain (FDTD) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan finite-Difference Time-Domain (FDTD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite-Difference Time-Domain (FDTD) bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite-Difference Time-Domain (FDTD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan finite-Difference Time-Domain (FDTD) diambil kasus yang memuat finite-Difference Time-Domain (FDTD), lalu finite-Difference Time-Domain (FDTD) dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite-Difference Time-Domain (FDTD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite-Difference Time-Domain (FDTD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian finite-Difference Time-Domain (FDTD) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan finite-Difference Time-Domain (FDTD) dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian contoh penerapan gagasan finite-Difference Time-Domain (FDTD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil finite-Difference Time-Domain (FDTD) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD) dalam contoh penerapan gagasan finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite-Difference Time-Domain (FDTD), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan finite-Difference Time-Domain (FDTD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite-Difference Time-Domain (FDTD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite-Difference Time-Domain (FDTD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan finite-Difference Time-Domain (FDTD) yang memuat finite-Difference Time-Domain (FDTD): diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada finite-Difference Time-Domain (FDTD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite-Difference Time-Domain (FDTD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite-Difference Time-Domain (FDTD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan finite-Difference Time-Domain (FDTD) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada finite-Difference Time-Domain (FDTD) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (SPICE menganalisis DC, AC, dan transien rangkaian); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian contoh penerapan gagasan finite-Difference Time-Domain (FDTD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil finite-Difference Time-Domain (FDTD) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD) dalam contoh penerapan gagasan finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite-Difference Time-Domain (FDTD) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — finite-Difference Time-Domain (FDTD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan finite-Difference Time-Domain (FDTD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite-Difference Time-Domain (FDTD) bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite-Difference Time-Domain (FDTD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan finite-Difference Time-Domain (FDTD) diambil kasus yang memuat finite-Difference Time-Domain (FDTD), lalu finite-Difference Time-Domain (FDTD) dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite-Difference Time-Domain (FDTD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite-Difference Time-Domain (FDTD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan finite-Difference Time-Domain (FDTD) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan finite-Difference Time-Domain (FDTD) dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian contoh penerapan gagasan finite-Difference Time-Domain (FDTD). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai finite-Difference Time-Domain (FDTD) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam finite-Difference Time-Domain (FDTD) dalam contoh penerapan gagasan finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite-Difference Time-Domain (FDTD), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — finite-Difference Time-Domain (FDTD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan finite-Difference Time-Domain (FDTD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite-Difference Time-Domain (FDTD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite-Difference Time-Domain (FDTD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan finite-Difference Time-Domain (FDTD) yang memuat finite-Difference Time-Domain (FDTD): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada finite-Difference Time-Domain (FDTD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite-Difference Time-Domain (FDTD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite-Difference Time-Domain (FDTD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan finite-Difference Time-Domain (FDTD) untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang yee cell". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Batas keabsahan uraian tentang yee cell</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian yee cell dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung yee cell; Penerapan yee cell pada kasus nyata; Salah tafsir yang lazim mengenai yee cell. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang yee cell sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian yee cell dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian batas keabsahan uraian tentang yee cell. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai yee cell — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian yee cell dalam batas keabsahan uraian tentang yee cell</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — yee cell — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang yee cell, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang yee cell yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang yee cell dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, yee cell meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang yee cell. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian batas keabsahan uraian tentang yee cell. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil yee cell dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang yee cell</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung yee cell pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — yee cell — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang yee cell, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang yee cell diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang yee cell. Ruang subbab sebelumnya ("Pengertian yee cell dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan yee cell pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian yee cell dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan yee cell pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang yee cell dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan yee cell pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian batas keabsahan uraian tentang yee cell. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai yee cell — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan yee cell pada kasus nyata dalam batas keabsahan uraian tentang yee cell</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti yee cell sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — yee cell — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang yee cell, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur yee cell diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi yee cell pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus yee cell dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada yee cell, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data yee cell yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang yee cell dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang yee cell. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung yee cell") dan subbab berikutnya ("Salah tafsir yang lazim mengenai yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil yee cell sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada yee cell rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang yee cell. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SPICE menganalisis DC, AC, dan transien rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian batas keabsahan uraian tentang yee cell. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil yee cell dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai yee cell dalam batas keabsahan uraian tentang yee cell</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — yee cell — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang yee cell. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang yee cell yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang yee cell. Ruang subbab sebelumnya ("Penerapan yee cell pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan yee cell pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada yee cell ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kopling FDTD-SPICE menangani elemen nonlinear); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian batas keabsahan uraian tentang yee cell. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil yee cell dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait yee cell dalam batas keabsahan uraian tentang yee cell</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — yee cell — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang yee cell, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang yee cell yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang yee cell. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai yee cell") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian batas keabsahan uraian tentang yee cell. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil yee cell dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam yee cell dalam batas keabsahan uraian tentang yee cell</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (yee cell) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang yee cell umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang yee cell diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang yee cell. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang yee cell untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang yee cell dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di EMP dan scattering; Mekanisme aplikasi di EMP dan scattering langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering; Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di EMP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aplikasi di EMP pada subbab ini</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di EMP dan scattering meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di EMP dan scattering langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di EMP dan scattering rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SPICE menganalisis DC, AC, dan transien rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di EMP dan scattering langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di EMP dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini</li>
    <li>Pokok scattering langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di EMP dan scattering") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di EMP dan scattering ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (FDTD memperbarui medan pada grid Yee langkah demi langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aplikasi di EMP pada subbab ini</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di EMP dan scattering langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di EMP dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di EMP dan scattering ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kepadatan mesh menentukan akurasi dan waktu komputasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di EMP dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di EMP dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di EMP dan scattering") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di EMP dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi di EMP dan scattering". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di EMP dan scattering rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan aplikasi di EMP dan scattering dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Batas keabsahan uraian tentang aplikasi di EMP dan scattering</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini; Mekanisme aplikasi di EMP dan scattering langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering; Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi di EMP dan scattering sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di EMP dan scattering. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di EMP dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi di EMP dan scattering umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering. Ruang subbab berikutnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di EMP dan scattering meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi di EMP dan scattering. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di EMP dan scattering langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di EMP dan scattering langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di EMP dan scattering. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di EMP dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering</li>
    <li>Pokok scattering langkah demi langkah pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di EMP dan scattering ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (FDTD memperbarui medan pada grid Yee langkah demi langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di EMP dan scattering. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di EMP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di EMP pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di EMP dan scattering dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di EMP dan scattering bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di EMP dan scattering dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di EMP dan scattering diambil kasus yang memuat aplikasi di EMP, lalu aplikasi di EMP dan scattering dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di EMP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di EMP dan scattering harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di EMP dan scattering langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di EMP dan scattering dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di EMP dan scattering. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di EMP dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di EMP dan scattering dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di EMP dan scattering bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di EMP dan scattering dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di EMP dan scattering diambil kasus yang memuat aplikasi di EMP, lalu aplikasi di EMP dan scattering dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di EMP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di EMP dan scattering harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di EMP dan scattering dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di EMP dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi di EMP dan scattering. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di EMP dalam batas keabsahan uraian tentang aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di EMP dan scattering dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di EMP dan scattering bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di EMP dan scattering dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi di EMP dan scattering diambil kasus yang memuat aplikasi di EMP, lalu aplikasi di EMP dan scattering dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di EMP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di EMP dan scattering harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi di EMP dan scattering untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar yee cell". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi di EMP dan scattering dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pertanyaan terbuka seputar yee cell</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui salah tafsir yang lazim mengenai yee cell; Pertanyaan terbuka terkait yee cell; Sejarah singkat pemahaman tentang yee cell; Teknik pengukuran yang terkait dengan yee cell. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar yee cell sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah tafsir yang lazim mengenai yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian pertanyaan terbuka seputar yee cell. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil yee cell dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai yee cell dalam pertanyaan terbuka seputar yee cell</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — yee cell — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar yee cell. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar yee cell yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar yee cell. Ruang subbab berikutnya ("Pertanyaan terbuka terkait yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, yee cell meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar yee cell. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada yee cell ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (FDTD memperbarui medan pada grid Yee langkah demi langkah); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian pertanyaan terbuka seputar yee cell. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil yee cell dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait yee cell dalam pertanyaan terbuka seputar yee cell</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — yee cell — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar yee cell. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar yee cell yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar yee cell dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai yee cell") dan subbab berikutnya ("Sejarah singkat pemahaman tentang yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian pertanyaan terbuka seputar yee cell. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok yee cell tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang yee cell dalam pertanyaan terbuka seputar yee cell</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — yee cell — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar yee cell, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar yee cell diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar yee cell dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait yee cell") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar yee cell dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian pertanyaan terbuka seputar yee cell. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai yee cell — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan yee cell dalam pertanyaan terbuka seputar yee cell</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — yee cell — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar yee cell, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar yee cell yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar yee cell. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang yee cell") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada yee cell ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (metode elemen hingga bekerja di kawasan frekuensi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian pertanyaan terbuka seputar yee cell. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok yee cell tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam yee cell dalam pertanyaan terbuka seputar yee cell</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (yee cell) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar yee cell umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar yee cell diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar yee cell. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar yee cell untuk dipakai pada bab berikutnya, "Bukti dan data mengenai absorbing boundary (PML)". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar yee cell dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Bukti dan data mengenai absorbing boundary (PML)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui mekanisme absorbing boundary (PML) langkah demi langkah; Bukti, data, dan contoh pendukung absorbing boundary (PML); Sejarah singkat pemahaman tentang absorbing boundary (PML); Teknik pengukuran yang terkait dengan absorbing boundary (PML). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai absorbing boundary (PML) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme absorbing boundary (PML) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian bukti dan data mengenai absorbing boundary (PML). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok absorbing boundary (PML) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme absorbing boundary (PML) langkah demi langkah dalam bukti dan data mengenai absorbing boundary (PML)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah absorbing boundary (PML), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — absorbing boundary (PML) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai absorbing boundary (PML). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks absorbing boundary (PML).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada absorbing boundary (PML), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai absorbing boundary (PML) yang memuat absorbing boundary (PML): diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada absorbing boundary (PML) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada absorbing boundary (PML) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada absorbing boundary (PML), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai absorbing boundary (PML). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, absorbing boundary (PML) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai absorbing boundary (PML). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada absorbing boundary (PML) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kepadatan mesh menentukan akurasi dan waktu komputasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian bukti dan data mengenai absorbing boundary (PML). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai absorbing boundary (PML) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai absorbing boundary (PML)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung absorbing boundary (PML) pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: absorbing boundary (PML) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — absorbing boundary (PML) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai absorbing boundary (PML). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada absorbing boundary (PML) bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal absorbing boundary (PML) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai absorbing boundary (PML) diambil kasus yang memuat absorbing boundary (PML), lalu absorbing boundary (PML) dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data absorbing boundary (PML) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga absorbing boundary (PML) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai absorbing boundary (PML). Ruang subbab sebelumnya ("Mekanisme absorbing boundary (PML) langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme absorbing boundary (PML) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai absorbing boundary (PML) dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian bukti dan data mengenai absorbing boundary (PML). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil absorbing boundary (PML) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang absorbing boundary (PML) dalam bukti dan data mengenai absorbing boundary (PML)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah absorbing boundary (PML), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks absorbing boundary (PML).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada absorbing boundary (PML), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai absorbing boundary (PML) yang memuat absorbing boundary (PML): diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada absorbing boundary (PML) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada absorbing boundary (PML) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada absorbing boundary (PML), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai absorbing boundary (PML). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung absorbing boundary (PML)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian bukti dan data mengenai absorbing boundary (PML). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok absorbing boundary (PML) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan absorbing boundary (PML) dalam bukti dan data mengenai absorbing boundary (PML)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti absorbing boundary (PML) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (absorbing boundary (PML)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai absorbing boundary (PML) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur absorbing boundary (PML) diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi absorbing boundary (PML) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus absorbing boundary (PML) dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada absorbing boundary (PML), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data absorbing boundary (PML) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang absorbing boundary (PML) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai absorbing boundary (PML). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang absorbing boundary (PML)") dan subbab berikutnya ("Sintesis sementara mengenai absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil absorbing boundary (PML) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada absorbing boundary (PML) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai absorbing boundary (PML). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem model perangkat SPICE tersedia langsung dari pustaka, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian bukti dan data mengenai absorbing boundary (PML). Pada akhir subbab, pembaca sanggup membedakan absorbing boundary (PML) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai absorbing boundary (PML).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai absorbing boundary (PML) dalam bukti dan data mengenai absorbing boundary (PML)</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: absorbing boundary (PML) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada absorbing boundary (PML) bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal absorbing boundary (PML) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai absorbing boundary (PML) diambil kasus yang memuat absorbing boundary (PML), lalu absorbing boundary (PML) dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data absorbing boundary (PML) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga absorbing boundary (PML) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai absorbing boundary (PML). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai absorbing boundary (PML) untuk dipakai pada bab berikutnya, "Model teoretis untuk yee cell". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai absorbing boundary (PML) dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Model teoretis untuk yee cell</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian yee cell dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar yee cell; Bukti, data, dan contoh pendukung yee cell; Batas keabsahan dan kegagalan model yee cell. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk yee cell sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian yee cell dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian model teoretis untuk yee cell. Pada akhir subbab, pembaca sanggup membedakan yee cell dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk yee cell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian yee cell dalam model teoretis untuk yee cell</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (yee cell) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk yee cell umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk yee cell diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk yee cell. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, yee cell meletakkan bekal bagi seluruh rangkaian model teoretis untuk yee cell. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan model teoretis untuk yee cell dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian model teoretis untuk yee cell. Pada akhir subbab, pembaca sanggup membedakan yee cell dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk yee cell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk yee cell</li>
    <li>Pokok hubungan dasar yee cell pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — yee cell — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk yee cell. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk yee cell yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk yee cell. Ruang subbab sebelumnya ("Pengertian yee cell dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian yee cell dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada yee cell ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kepadatan mesh menentukan akurasi dan waktu komputasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian model teoretis untuk yee cell. Pada akhir subbab, pembaca sanggup membedakan yee cell dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk yee cell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk yee cell</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung yee cell pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — yee cell — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk yee cell, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk yee cell diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk yee cell. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar yee cell") dan subbab berikutnya ("Batas keabsahan dan kegagalan model yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan model teoretis untuk yee cell dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian model teoretis untuk yee cell. Pada akhir subbab, pembaca sanggup membedakan yee cell dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk yee cell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk yee cell</li>
    <li>Pokok kegagalan model yee cell pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti yee cell sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — yee cell — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk yee cell. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur yee cell diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi yee cell pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus yee cell dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada yee cell, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data yee cell yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang yee cell dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk yee cell. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung yee cell") dan subbab berikutnya ("Sejarah singkat pemahaman tentang yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil yee cell sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian model teoretis untuk yee cell. Pada akhir subbab, pembaca sanggup membedakan yee cell dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk yee cell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang yee cell dalam model teoretis untuk yee cell</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — yee cell — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk yee cell. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk yee cell yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk yee cell. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk yee cell untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi di EMP dan scattering". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Model teoretis untuk aplikasi di EMP dan scattering</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di EMP dan scattering; Mekanisme aplikasi di EMP dan scattering langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering; Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi di EMP dan scattering sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian model teoretis untuk aplikasi di EMP dan scattering. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di EMP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk aplikasi di EMP dan scattering</li>
    <li>Pokok hubungan dasar aplikasi di EMP pada subbab ini</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di EMP dan scattering. Ruang subbab berikutnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di EMP dan scattering meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi di EMP dan scattering. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di EMP dan scattering langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di EMP dan scattering rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi di EMP dan scattering. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di EMP dan scattering langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian model teoretis untuk aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di EMP dalam model teoretis untuk aplikasi di EMP dan scattering</li>
    <li>Pokok scattering langkah demi langkah pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di EMP dan scattering") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di EMP dan scattering ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kepadatan mesh menentukan akurasi dan waktu komputasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian model teoretis untuk aplikasi di EMP dan scattering. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi di EMP dan scattering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk aplikasi di EMP dan scattering</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di EMP pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di EMP dan scattering umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di EMP dan scattering langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian model teoretis untuk aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di EMP dalam model teoretis untuk aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian model teoretis untuk aplikasi di EMP dan scattering. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di EMP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi di EMP dalam model teoretis untuk aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di EMP dan scattering dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi di EMP dan scattering umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di EMP dan scattering bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di EMP dan scattering dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi di EMP dan scattering diambil kasus yang memuat aplikasi di EMP, lalu aplikasi di EMP dan scattering dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di EMP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di EMP dan scattering harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi di EMP dan scattering untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada absorbing boundary (PML)". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi di EMP dan scattering dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di EMP dan scattering, kekeliruan khas pembaca adalah tertukar antara aplikasi di EMP dan scattering, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Besaran dan hubungan kunci pada absorbing boundary (PML)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui bukti, data, dan contoh pendukung absorbing boundary (PML); Batas keabsahan dan kegagalan model absorbing boundary (PML); Pertanyaan terbuka terkait absorbing boundary (PML); Teknik pengukuran yang terkait dengan absorbing boundary (PML). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada absorbing boundary (PML) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian besaran dan hubungan kunci pada absorbing boundary (PML). Pada akhir subbab, pembaca sanggup membedakan absorbing boundary (PML) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada absorbing boundary (PML).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada absorbing boundary (PML)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung absorbing boundary (PML) pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti absorbing boundary (PML) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur absorbing boundary (PML) diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi absorbing boundary (PML) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus absorbing boundary (PML) dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada absorbing boundary (PML), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data absorbing boundary (PML) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang absorbing boundary (PML) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada absorbing boundary (PML). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, absorbing boundary (PML) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada absorbing boundary (PML). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil absorbing boundary (PML) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian besaran dan hubungan kunci pada absorbing boundary (PML). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok absorbing boundary (PML) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada absorbing boundary (PML)</li>
    <li>Pokok kegagalan model absorbing boundary (PML) pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: absorbing boundary (PML) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada absorbing boundary (PML) bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal absorbing boundary (PML) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada absorbing boundary (PML) diambil kasus yang memuat absorbing boundary (PML), lalu absorbing boundary (PML) dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data absorbing boundary (PML) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga absorbing boundary (PML) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada absorbing boundary (PML). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung absorbing boundary (PML)") dan subbab berikutnya ("Pertanyaan terbuka terkait absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada absorbing boundary (PML) dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian besaran dan hubungan kunci pada absorbing boundary (PML). Pada akhir subbab, pembaca sanggup membedakan absorbing boundary (PML) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada absorbing boundary (PML).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait absorbing boundary (PML) dalam besaran dan hubungan kunci pada absorbing boundary (PML)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah absorbing boundary (PML), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Unsur istilah yang menyusunnya (absorbing boundary (PML)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada absorbing boundary (PML) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks absorbing boundary (PML).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada absorbing boundary (PML), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada absorbing boundary (PML) yang memuat absorbing boundary (PML): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada absorbing boundary (PML) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada absorbing boundary (PML) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada absorbing boundary (PML), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada absorbing boundary (PML) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model absorbing boundary (PML)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian besaran dan hubungan kunci pada absorbing boundary (PML). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok absorbing boundary (PML) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan absorbing boundary (PML) dalam besaran dan hubungan kunci pada absorbing boundary (PML)</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: absorbing boundary (PML) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada absorbing boundary (PML) bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal absorbing boundary (PML) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada absorbing boundary (PML) diambil kasus yang memuat absorbing boundary (PML), lalu absorbing boundary (PML) dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data absorbing boundary (PML) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga absorbing boundary (PML) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada absorbing boundary (PML). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait absorbing boundary (PML)") dan subbab berikutnya ("Sintesis sementara mengenai absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada absorbing boundary (PML) dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada absorbing boundary (PML), kekeliruan khas pembaca adalah tertukar antara absorbing boundary (PML) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian besaran dan hubungan kunci pada absorbing boundary (PML). Pada akhir subbab, pembaca sanggup membedakan absorbing boundary (PML) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada absorbing boundary (PML).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai absorbing boundary (PML) dalam besaran dan hubungan kunci pada absorbing boundary (PML)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: absorbing boundary (PML) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Unsur istilah yang menyusunnya (absorbing boundary (PML)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada absorbing boundary (PML) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada absorbing boundary (PML) bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal absorbing boundary (PML) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada absorbing boundary (PML) diambil kasus yang memuat absorbing boundary (PML), lalu absorbing boundary (PML) dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data absorbing boundary (PML) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga absorbing boundary (PML) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada absorbing boundary (PML). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada absorbing boundary (PML) untuk dipakai pada bab berikutnya, "Absorbing boundary (PML)". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada absorbing boundary (PML) dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Absorbing boundary (PML)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian absorbing boundary (PML) dan kedudukannya dalam bab ini; Mekanisme absorbing boundary (PML) langkah demi langkah; Bukti, data, dan contoh pendukung absorbing boundary (PML); Salah tafsir yang lazim mengenai absorbing boundary (PML). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan absorbing boundary (PML) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian absorbing boundary (PML) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian absorbing boundary (PML). Pada akhir subbab, pembaca sanggup membedakan absorbing boundary (PML) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam absorbing boundary (PML).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian absorbing boundary (PML) dalam absorbing boundary (PML)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah absorbing boundary (PML), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks absorbing boundary (PML).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada absorbing boundary (PML), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang absorbing boundary (PML) yang memuat absorbing boundary (PML): diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada absorbing boundary (PML) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada absorbing boundary (PML) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada absorbing boundary (PML), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam absorbing boundary (PML). Ruang subbab berikutnya ("Mekanisme absorbing boundary (PML) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, absorbing boundary (PML) meletakkan bekal bagi seluruh rangkaian absorbing boundary (PML). Ke depan, hasilnya diteruskan ke "Mekanisme absorbing boundary (PML) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme absorbing boundary (PML) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian absorbing boundary (PML). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok absorbing boundary (PML) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme absorbing boundary (PML) langkah demi langkah dalam absorbing boundary (PML)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: absorbing boundary (PML) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — absorbing boundary (PML) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam absorbing boundary (PML). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada absorbing boundary (PML) bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal absorbing boundary (PML) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi absorbing boundary (PML) diambil kasus yang memuat absorbing boundary (PML), lalu absorbing boundary (PML) dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data absorbing boundary (PML) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga absorbing boundary (PML) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam absorbing boundary (PML). Ruang subbab sebelumnya ("Pengertian absorbing boundary (PML) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian absorbing boundary (PML) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan absorbing boundary (PML) dengan pakem SPICE menganalisis DC, AC, dan transien rangkaian; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada absorbing boundary (PML), kekeliruan khas pembaca adalah tertukar antara absorbing boundary (PML) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian absorbing boundary (PML). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok absorbing boundary (PML) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam absorbing boundary (PML)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung absorbing boundary (PML) pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti absorbing boundary (PML) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Unsur istilah yang menyusunnya (absorbing boundary (PML)) diurai lebih dulu, sebab kekeliruan pada absorbing boundary (PML) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur absorbing boundary (PML) diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi absorbing boundary (PML) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus absorbing boundary (PML) dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada absorbing boundary (PML), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data absorbing boundary (PML) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang absorbing boundary (PML) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini absorbing boundary (PML) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme absorbing boundary (PML) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme absorbing boundary (PML) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil absorbing boundary (PML) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian absorbing boundary (PML). Pada akhir subbab, pembaca sanggup membedakan absorbing boundary (PML) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam absorbing boundary (PML).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai absorbing boundary (PML) dalam absorbing boundary (PML)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah absorbing boundary (PML), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — absorbing boundary (PML) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di absorbing boundary (PML), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks absorbing boundary (PML).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada absorbing boundary (PML), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang absorbing boundary (PML) yang memuat absorbing boundary (PML): diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada absorbing boundary (PML) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada absorbing boundary (PML) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada absorbing boundary (PML), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam absorbing boundary (PML). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung absorbing boundary (PML)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada absorbing boundary (PML) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kopling FDTD-SPICE menangani elemen nonlinear); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian absorbing boundary (PML). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai absorbing boundary (PML) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang absorbing boundary (PML) dalam absorbing boundary (PML)</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah absorbing boundary (PML), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — absorbing boundary (PML) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam absorbing boundary (PML). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks absorbing boundary (PML).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada absorbing boundary (PML), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang absorbing boundary (PML) yang memuat absorbing boundary (PML): diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada absorbing boundary (PML) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada absorbing boundary (PML) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada absorbing boundary (PML), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam absorbing boundary (PML). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai absorbing boundary (PML)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan absorbing boundary (PML)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan absorbing boundary (PML)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan absorbing boundary (PML) secara tepat dalam rangkaian absorbing boundary (PML). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil absorbing boundary (PML) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan absorbing boundary (PML) dalam absorbing boundary (PML)</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti absorbing boundary (PML) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Istilah penyusunnya — absorbing boundary (PML) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam absorbing boundary (PML). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur absorbing boundary (PML) diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi absorbing boundary (PML) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus absorbing boundary (PML) dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada absorbing boundary (PML), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data absorbing boundary (PML) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang absorbing boundary (PML) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam absorbing boundary (PML). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang absorbing boundary (PML)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang absorbing boundary (PML)" sebagai bekal masuk; tanpa bekal itu, absorbing boundary (PML) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal absorbing boundary (PML) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi di EMP dan scattering". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil absorbing boundary (PML) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada absorbing boundary (PML) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam absorbing boundary (PML). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kepadatan mesh menentukan akurasi dan waktu komputasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Contoh penerapan gagasan aplikasi di EMP dan scattering</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini; Mekanisme aplikasi di EMP dan scattering langkah demi langkah; Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering; Pertanyaan terbuka terkait aplikasi di EMP dan scattering. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi di EMP dan scattering sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di EMP dalam contoh penerapan gagasan aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan aplikasi di EMP dan scattering umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi di EMP dan scattering. Ruang subbab berikutnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di EMP dan scattering meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi di EMP dan scattering. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di EMP dan scattering langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di EMP dan scattering langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di EMP dalam contoh penerapan gagasan aplikasi di EMP dan scattering</li>
    <li>Pokok scattering langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem metode elemen hingga bekerja di kawasan frekuensi diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di EMP dan scattering ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kepadatan mesh menentukan akurasi dan waktu komputasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di EMP dalam contoh penerapan gagasan aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di EMP dan scattering langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di EMP dan scattering rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan aplikasi di EMP dan scattering. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di EMP dan scattering. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di EMP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di EMP dalam contoh penerapan gagasan aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian contoh penerapan gagasan aplikasi di EMP dan scattering. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi di EMP dan scattering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di EMP dalam contoh penerapan gagasan aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di EMP dan scattering dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di EMP dan scattering bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di EMP dan scattering dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi di EMP dan scattering diambil kasus yang memuat aplikasi di EMP, lalu aplikasi di EMP dan scattering dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di EMP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di EMP dan scattering harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi di EMP dan scattering untuk dipakai pada bab berikutnya, "Pendalaman: yee cell". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi di EMP dan scattering dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Pendalaman: yee cell</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar yee cell; Penerapan yee cell pada kasus nyata; Salah tafsir yang lazim mengenai yee cell; Pertanyaan terbuka terkait yee cell. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: yee cell sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian pendalaman: yee cell. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok yee cell tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: yee cell</li>
    <li>Pokok hubungan dasar yee cell pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — yee cell — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: yee cell, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: yee cell diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem kepadatan mesh menentukan akurasi dan waktu komputasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: yee cell dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan yee cell pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, yee cell meletakkan bekal bagi seluruh rangkaian pendalaman: yee cell. Ke depan, hasilnya diteruskan ke "Penerapan yee cell pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan pendalaman: yee cell dengan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada yee cell, kekeliruan khas pembaca adalah tertukar antara yee cell dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan yee cell pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian pendalaman: yee cell. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai yee cell — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan yee cell pada kasus nyata dalam pendalaman: yee cell</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — yee cell — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: yee cell. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: yee cell yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: yee cell dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar yee cell") dan subbab berikutnya ("Salah tafsir yang lazim mengenai yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada yee cell ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kepadatan mesh menentukan akurasi dan waktu komputasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian pendalaman: yee cell. Pada akhir subbab, pembaca sanggup membedakan yee cell dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: yee cell.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai yee cell dalam pendalaman: yee cell</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Pembaca dikenalkan pada kosakata pokoknya — yee cell — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: yee cell, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: yee cell diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem metode elemen hingga bekerja di kawasan frekuensi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: yee cell. Ruang subbab sebelumnya ("Penerapan yee cell pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan yee cell pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan pendalaman: yee cell dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada yee cell, kekeliruan khas pembaca adalah tertukar antara yee cell dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian pendalaman: yee cell. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai yee cell — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait yee cell dalam pendalaman: yee cell</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (yee cell) diurai lebih dulu, sebab kekeliruan pada pendalaman: yee cell umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: yee cell yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: yee cell. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai yee cell") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian pendalaman: yee cell. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok yee cell tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam yee cell dalam pendalaman: yee cell</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (yee cell) diurai lebih dulu, sebab kekeliruan pada pendalaman: yee cell umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: yee cell diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem FDTD memperbarui medan pada grid Yee langkah demi langkah sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: yee cell dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: yee cell untuk dipakai pada bab berikutnya, "Bukti dan data mengenai finite-Difference Time-Domain (FDTD)". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan pendalaman: yee cell dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Bukti dan data mengenai finite-Difference Time-Domain (FDTD)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar finite-Difference Time-Domain (FDTD); Mekanisme finite-Difference Time-Domain (FDTD) langkah demi langkah; Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata; Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai finite-Difference Time-Domain (FDTD) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian bukti dan data mengenai finite-Difference Time-Domain (FDTD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil finite-Difference Time-Domain (FDTD) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai finite-Difference Time-Domain (FDTD)</li>
    <li>Pokok hubungan dasar finite-Difference Time-Domain (FDTD) pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah finite-Difference Time-Domain (FDTD), dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai finite-Difference Time-Domain (FDTD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks finite-Difference Time-Domain (FDTD).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada finite-Difference Time-Domain (FDTD), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai finite-Difference Time-Domain (FDTD) yang memuat finite-Difference Time-Domain (FDTD): diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada finite-Difference Time-Domain (FDTD) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada finite-Difference Time-Domain (FDTD) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada finite-Difference Time-Domain (FDTD), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai finite-Difference Time-Domain (FDTD) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme finite-Difference Time-Domain (FDTD) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, finite-Difference Time-Domain (FDTD) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai finite-Difference Time-Domain (FDTD). Ke depan, hasilnya diteruskan ke "Mekanisme finite-Difference Time-Domain (FDTD) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada finite-Difference Time-Domain (FDTD) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (model perangkat SPICE tersedia langsung dari pustaka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme finite-Difference Time-Domain (FDTD) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian bukti dan data mengenai finite-Difference Time-Domain (FDTD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite-Difference Time-Domain (FDTD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme finite-Difference Time-Domain (FDTD) langkah demi langkah dalam bukti dan data mengenai finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite-Difference Time-Domain (FDTD) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — finite-Difference Time-Domain (FDTD) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai finite-Difference Time-Domain (FDTD), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite-Difference Time-Domain (FDTD) bertumpu pada pakem kelompok ini: metode elemen hingga bekerja di kawasan frekuensi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite-Difference Time-Domain (FDTD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai finite-Difference Time-Domain (FDTD) diambil kasus yang memuat finite-Difference Time-Domain (FDTD), lalu finite-Difference Time-Domain (FDTD) dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite-Difference Time-Domain (FDTD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite-Difference Time-Domain (FDTD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar finite-Difference Time-Domain (FDTD)") dan subbab berikutnya ("Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai finite-Difference Time-Domain (FDTD) dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada finite-Difference Time-Domain (FDTD), kekeliruan khas pembaca adalah tertukar antara finite-Difference Time-Domain (FDTD) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian bukti dan data mengenai finite-Difference Time-Domain (FDTD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite-Difference Time-Domain (FDTD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata dalam bukti dan data mengenai finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: finite-Difference Time-Domain (FDTD) dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai finite-Difference Time-Domain (FDTD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada finite-Difference Time-Domain (FDTD) bertumpu pada pakem kelompok ini: kopling FDTD-SPICE menangani elemen nonlinear. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal finite-Difference Time-Domain (FDTD) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai finite-Difference Time-Domain (FDTD) diambil kasus yang memuat finite-Difference Time-Domain (FDTD), lalu finite-Difference Time-Domain (FDTD) dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data finite-Difference Time-Domain (FDTD) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga finite-Difference Time-Domain (FDTD) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Mekanisme finite-Difference Time-Domain (FDTD) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme finite-Difference Time-Domain (FDTD) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai finite-Difference Time-Domain (FDTD) dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada finite-Difference Time-Domain (FDTD), kekeliruan khas pembaca adalah tertukar antara finite-Difference Time-Domain (FDTD) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian bukti dan data mengenai finite-Difference Time-Domain (FDTD). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok finite-Difference Time-Domain (FDTD) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD) dalam bukti dan data mengenai finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite-Difference Time-Domain (FDTD) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai finite-Difference Time-Domain (FDTD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite-Difference Time-Domain (FDTD) diringkas oleh pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite-Difference Time-Domain (FDTD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite-Difference Time-Domain (FDTD) dari awal sampai akhir: rumusan soal, penerapan pakem SPICE menganalisis DC, AC, dan transien rangkaian pada finite-Difference Time-Domain (FDTD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite-Difference Time-Domain (FDTD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite-Difference Time-Domain (FDTD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan finite-Difference Time-Domain (FDTD) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kepadatan mesh menentukan akurasi dan waktu komputasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite-Difference Time-Domain (FDTD) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan finite-Difference Time-Domain (FDTD) secara tepat dalam rangkaian bukti dan data mengenai finite-Difference Time-Domain (FDTD). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil finite-Difference Time-Domain (FDTD) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang finite-Difference Time-Domain (FDTD) dalam bukti dan data mengenai finite-Difference Time-Domain (FDTD)</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti finite-Difference Time-Domain (FDTD) sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (finite-Difference Time-Domain (FDTD)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai finite-Difference Time-Domain (FDTD) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur finite-Difference Time-Domain (FDTD) diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi finite-Difference Time-Domain (FDTD) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus finite-Difference Time-Domain (FDTD) dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada finite-Difference Time-Domain (FDTD), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data finite-Difference Time-Domain (FDTD) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang finite-Difference Time-Domain (FDTD) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai finite-Difference Time-Domain (FDTD). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait finite-Difference Time-Domain (FDTD)" sebagai bekal masuk; tanpa bekal itu, finite-Difference Time-Domain (FDTD) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai finite-Difference Time-Domain (FDTD) untuk dipakai pada bab berikutnya, "Studi kasus: yee cell pada sistem nyata". Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem metode elemen hingga bekerja di kawasan frekuensi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil finite-Difference Time-Domain (FDTD) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Studi kasus: yee cell pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui bukti, data, dan contoh pendukung yee cell; Batas keabsahan dan kegagalan model yee cell; Pertanyaan terbuka terkait yee cell; Sejarah singkat pemahaman tentang yee cell. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: yee cell pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian studi kasus: yee cell pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai yee cell — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: yee cell pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung yee cell pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — yee cell — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: yee cell pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: yee cell pada sistem nyata diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: yee cell pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, yee cell meletakkan bekal bagi seluruh rangkaian studi kasus: yee cell pada sistem nyata. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan studi kasus: yee cell pada sistem nyata dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian studi kasus: yee cell pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan yee cell dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: yee cell pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: yee cell pada sistem nyata</li>
    <li>Pokok kegagalan model yee cell pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (yee cell) diurai lebih dulu, sebab kekeliruan pada studi kasus: yee cell pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: yee cell pada sistem nyata diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: yee cell pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung yee cell") dan subbab berikutnya ("Pertanyaan terbuka terkait yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan studi kasus: yee cell pada sistem nyata dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian studi kasus: yee cell pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai yee cell — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait yee cell dalam studi kasus: yee cell pada sistem nyata</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — yee cell — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: yee cell pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: model perangkat SPICE tersedia langsung dari pustaka. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: yee cell pada sistem nyata diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem SPICE menganalisis DC, AC, dan transien rangkaian sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: yee cell pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model yee cell") dan subbab berikutnya ("Sejarah singkat pemahaman tentang yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan studi kasus: yee cell pada sistem nyata dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian studi kasus: yee cell pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan yee cell dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: yee cell pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang yee cell dalam studi kasus: yee cell pada sistem nyata</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah yee cell, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — yee cell — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: yee cell pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks yee cell.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada yee cell, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: yee cell pada sistem nyata yang memuat yee cell: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada yee cell baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada yee cell diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada yee cell, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: yee cell pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait yee cell") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian studi kasus: yee cell pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai yee cell — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam yee cell dalam studi kasus: yee cell pada sistem nyata</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti yee cell sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (yee cell) diurai lebih dulu, sebab kekeliruan pada studi kasus: yee cell pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur yee cell diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi yee cell pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus yee cell dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada yee cell, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data yee cell yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang yee cell dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: yee cell pada sistem nyata. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang yee cell") dan subbab berikutnya ("Sintesis sementara mengenai yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai yee cell", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil yee cell sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai yee cell</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan yee cell secara tepat dalam rangkaian studi kasus: yee cell pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai yee cell — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai yee cell dalam studi kasus: yee cell pada sistem nyata</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: yee cell dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — FDTD memperbarui medan pada grid Yee langkah demi langkah. Unsur istilah yang menyusunnya (yee cell) diurai lebih dulu, sebab kekeliruan pada studi kasus: yee cell pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada yee cell bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal yee cell dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: yee cell pada sistem nyata diambil kasus yang memuat yee cell, lalu yee cell dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data yee cell dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga yee cell harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: yee cell pada sistem nyata. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam yee cell") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam yee cell" sebagai bekal masuk; tanpa bekal itu, yee cell kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: yee cell pada sistem nyata untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi di EMP dan scattering pada sistem nyata". Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan studi kasus: yee cell pada sistem nyata dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Studi kasus: aplikasi di EMP dan scattering pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini; Mekanisme aplikasi di EMP dan scattering langkah demi langkah; Penerapan aplikasi di EMP dan scattering pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi di EMP dan scattering pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di EMP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di EMP dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi di EMP dan scattering pada sistem nyata yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Ruang subbab berikutnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di EMP dan scattering meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di EMP dan scattering langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di EMP dan scattering langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di EMP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di EMP dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata</li>
    <li>Pokok scattering langkah demi langkah pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi di EMP dan scattering pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: model perangkat SPICE tersedia langsung dari pustaka. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi di EMP dan scattering pada sistem nyata yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem kopling FDTD-SPICE menangani elemen nonlinear diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di EMP dan scattering pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di EMP dan scattering dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di EMP dan scattering pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kepadatan mesh menentukan akurasi dan waktu komputasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di EMP dan scattering ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (model perangkat SPICE tersedia langsung dari pustaka); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di EMP dan scattering pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di EMP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di EMP dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata</li>
    <li>Pokok scattering pada kasus nyata pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi di EMP dan scattering pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: SPICE menganalisis DC, AC, dan transien rangkaian. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di EMP dan scattering langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem FDTD memperbarui medan pada grid Yee langkah demi langkah; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di EMP dan scattering rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem SPICE menganalisis DC, AC, dan transien rangkaian, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di EMP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di EMP dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi di EMP dan scattering pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem kepadatan mesh menentukan akurasi dan waktu komputasi pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Ruang subbab sebelumnya ("Penerapan aplikasi di EMP dan scattering pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di EMP dan scattering pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di EMP dan scattering rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di EMP dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem FDTD memperbarui medan pada grid Yee langkah demi langkah pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi di EMP dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kopling FDTD-SPICE menangani elemen nonlinear. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi di EMP dan scattering pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: FDTD memperbarui medan pada grid Yee langkah demi langkah. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi di EMP dan scattering pada sistem nyata yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem kepadatan mesh menentukan akurasi dan waktu komputasi diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi di EMP dan scattering pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi di EMP dan scattering pada sistem nyata untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem model perangkat SPICE tersedia langsung dari pustaka dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi di EMP dan scattering; Mekanisme aplikasi di EMP dan scattering langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering; Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di EMP dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering</li>
    <li>Pokok hubungan dasar aplikasi di EMP pada subbab ini</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: kopling FDTD-SPICE menangani elemen nonlinear; dimensi hitung terkait: metode elemen hingga bekerja di kawasan frekuensi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di EMP dan scattering dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — metode elemen hingga bekerja di kawasan frekuensi. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di EMP dan scattering bertumpu pada pakem kelompok ini: SPICE menganalisis DC, AC, dan transien rangkaian. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di EMP dan scattering dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering diambil kasus yang memuat aplikasi di EMP, lalu aplikasi di EMP dan scattering dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di EMP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di EMP dan scattering harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Ruang subbab berikutnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di EMP dan scattering meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi di EMP dan scattering langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering dengan pakem kepadatan mesh menentukan akurasi dan waktu komputasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di EMP dan scattering, kekeliruan khas pembaca adalah tertukar antara aplikasi di EMP dan scattering, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi di EMP dan scattering langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi di EMP dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering</li>
    <li>Pokok scattering langkah demi langkah pada subbab ini</li>
    <li>Kerangka: FDTD memperbarui medan pada grid Yee langkah demi langkah; dimensi hitung terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi di EMP dan scattering sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi di EMP dan scattering diringkas oleh pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi di EMP dan scattering pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi di EMP dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada aplikasi di EMP dan scattering, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi di EMP yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi di EMP dan scattering dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi di EMP dan scattering") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem SPICE menganalisis DC, AC, dan transien rangkaian; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi di EMP dan scattering sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi di EMP dan scattering rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem metode elemen hingga bekerja di kawasan frekuensi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering</li>
    <li>Pokok kegagalan model aplikasi di EMP pada subbab ini</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: model perangkat SPICE tersedia langsung dari pustaka. Istilah penyusunnya — aplikasi di EMP; scattering — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Mekanisme aplikasi di EMP dan scattering langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi di EMP dan scattering langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem metode elemen hingga bekerja di kawasan frekuensi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di EMP dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; dimensi hitung terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi di EMP dan scattering dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — model perangkat SPICE tersedia langsung dari pustaka. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi di EMP dan scattering bertumpu pada pakem kelompok ini: kepadatan mesh menentukan akurasi dan waktu komputasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi di EMP dan scattering dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering diambil kasus yang memuat aplikasi di EMP, lalu aplikasi di EMP dan scattering dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi di EMP dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi di EMP dan scattering harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi di EMP dan scattering, kekeliruan khas pembaca adalah tertukar antara aplikasi di EMP dan scattering, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di EMP — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi di EMP dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem FDTD memperbarui medan pada grid Yee langkah demi langkah diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem SPICE menganalisis DC, AC, dan transien rangkaian dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di EMP tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi di EMP dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: SPICE menganalisis DC, AC, dan transien rangkaian</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: metode elemen hingga bekerja di kawasan frekuensi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi di EMP; scattering — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kopling FDTD-SPICE menangani elemen nonlinear. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem SPICE menganalisis DC, AC, dan transien rangkaian diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi di EMP dan scattering") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di EMP dan scattering", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi di EMP dan scattering</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di EMP dan scattering secara tepat dalam rangkaian perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Pada akhir subbab, pembaca sanggup membedakan aplikasi di EMP dari scattering dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di EMP dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering</li>
    <li>Pokok scattering pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di EMP dan scattering, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: SPICE menganalisis DC, AC, dan transien rangkaian. Unsur istilah yang menyusunnya (aplikasi di EMP; scattering) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: metode elemen hingga bekerja di kawasan frekuensi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di EMP dan scattering.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di EMP dan scattering, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering yang memuat aplikasi di EMP: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada aplikasi di EMP dan scattering baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di EMP diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di EMP dan scattering, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi di EMP dan scattering" sebagai bekal masuk; tanpa bekal itu, aplikasi di EMP dan scattering kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami aplikasi di EMP dan scattering untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD". Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem FDTD memperbarui medan pada grid Yee langkah demi langkah dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Komputasi Numerik untuk Elektromagnetik: FDTD" (Bidang Kelistrikan, cabang Rangkaian Listrik dan Elektromagnetik, kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; dimensi hitung terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: model perangkat SPICE tersedia langsung dari pustaka; dimensi hitung terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem kopling FDTD-SPICE menangani elemen nonlinear pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem model perangkat SPICE tersedia langsung dari pustaka; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kepadatan mesh menentukan akurasi dan waktu komputasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kopling FDTD-SPICE menangani elemen nonlinear sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD dengan pakem model perangkat SPICE tersedia langsung dari pustaka; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: SPICE menganalisis DC, AC, dan transien rangkaian; kerangka kerja terkait: FDTD memperbarui medan pada grid Yee langkah demi langkah</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem model perangkat SPICE tersedia langsung dari pustaka diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rangkaian Listrik dan Elektromagnetik, pokok ini bertumpu pada pakem kopling FDTD-SPICE menangani elemen nonlinear dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kopling FDTD-SPICE menangani elemen nonlinear</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD dengan pakem metode elemen hingga bekerja di kawasan frekuensi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kepadatan mesh menentukan akurasi dan waktu komputasi; kerangka kerja terkait: model perangkat SPICE tersedia langsung dari pustaka</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik: FDTD memperbarui medan pada grid Yee langkah demi langkah. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: kepadatan mesh menentukan akurasi dan waktu komputasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem metode elemen hingga bekerja di kawasan frekuensi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rangkaian Listrik dan Elektromagnetik ditopang oleh pakem kopling FDTD-SPICE menangani elemen nonlinear; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: metode elemen hingga bekerja di kawasan frekuensi; kerangka kerja terkait: kepadatan mesh menentukan akurasi dan waktu komputasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik — kepadatan mesh menentukan akurasi dan waktu komputasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: FDTD memperbarui medan pada grid Yee langkah demi langkah. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem model perangkat SPICE tersedia langsung dari pustaka sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Simulasi Rangkaian dan Komputasi Elektromagnetik. Dalam susunan cabang Rangkaian Listrik dan Elektromagnetik, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: komputasi Numerik untuk Elektromagnetik: FDTD dengan pakem kopling FDTD-SPICE menangani elemen nonlinear; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

</details>
