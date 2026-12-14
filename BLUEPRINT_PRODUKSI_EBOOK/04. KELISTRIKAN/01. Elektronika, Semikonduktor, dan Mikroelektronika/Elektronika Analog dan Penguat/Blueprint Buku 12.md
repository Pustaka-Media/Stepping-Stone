<h1>Op-Amp Aplikasi: Filter Aktif dan Oscillator</h1>

<h2>Daftar Bab Buku 12</h2>

<p><strong>Batas Cakupan:</strong> Low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple feedback); Wien bridge oscillator; Schmitt trigger; integrator/derivative. TIDAK membahas filter digital (di cabang Telekomunikasi, Jaringan, dan Pengolahan Sinyal)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem saturasi keluaran dibatasi tegangan rel catu daya pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem voltage follower: gain satu, impedansi masukan sangat tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; kerangka kerja terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem saturasi keluaran dibatasi tegangan rel catu daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; kerangka kerja terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; kerangka kerja terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator dengan pakem gain besar menukar bandwidth yang lebih sempit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator dengan pakem saturasi keluaran dibatasi tegangan rel catu daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan peta dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem saturasi keluaran dibatasi tegangan rel catu daya pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: op-Amp Aplikasi: Filter Aktif dan Oscillator untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem saturasi keluaran dibatasi tegangan rel catu daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui besaran penentu dan hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple; Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah; Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple; Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key pada subbab ini</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem gain besar menukar bandwidth yang lebih sempit diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab berikutnya ("Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ke depan, hasilnya diteruskan ke "Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem saturasi keluaran dibatasi tegangan rel catu daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat non-inverting: gain = 1 + R2/R1, sefasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple langkah demi langkah pada subbab ini</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; kerangka kerja terkait: filter aktif memadukan op-amp dengan jaringan RC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem gain besar menukar bandwidth yang lebih sempit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, kekeliruan khas pembaca adalah tertukar antara low-pass/high-pass/band-pass filter aktif (Sallen-Key dan multiple, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat non-inverting: gain = 1 + R2/R1, sefasa diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem saturasi keluaran dibatasi tegangan rel catu daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; dimensi hitung terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem gain besar menukar bandwidth yang lebih sempit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem voltage follower: gain satu, impedansi masukan sangat tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; kerangka kerja terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem saturasi keluaran dibatasi tegangan rel catu daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat non-inverting: gain = 1 + R2/R1, sefasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: voltage follower: gain satu, impedansi masukan sangat tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem saturasi keluaran dibatasi tegangan rel catu daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple untuk dipakai pada bab berikutnya, "Model teoretis untuk wien bridge oscillator". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Model teoretis untuk wien bridge oscillator</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui pengertian wien bridge oscillator dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar wien bridge oscillator; Bukti, data, dan contoh pendukung wien bridge oscillator; Penerapan wien bridge oscillator pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk wien bridge oscillator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wien bridge oscillator dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian model teoretis untuk wien bridge oscillator. Pada akhir subbab, pembaca sanggup membedakan wien bridge oscillator dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk wien bridge oscillator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wien bridge oscillator dalam model teoretis untuk wien bridge oscillator</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wien bridge oscillator, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: voltage follower: gain satu, impedansi masukan sangat tinggi. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk wien bridge oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wien bridge oscillator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wien bridge oscillator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk wien bridge oscillator yang memuat wien bridge oscillator: diketahui dan ditanyakan ditulis lebih dulu, pakem saturasi keluaran dibatasi tegangan rel catu daya diterapkan pada wien bridge oscillator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wien bridge oscillator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wien bridge oscillator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk wien bridge oscillator. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wien bridge oscillator meletakkan bekal bagi seluruh rangkaian model teoretis untuk wien bridge oscillator. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem filter aktif memadukan op-amp dengan jaringan RC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian model teoretis untuk wien bridge oscillator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wien bridge oscillator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk wien bridge oscillator</li>
    <li>Pokok hubungan dasar wien bridge oscillator pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wien bridge oscillator, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk wien bridge oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wien bridge oscillator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wien bridge oscillator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk wien bridge oscillator yang memuat wien bridge oscillator: diketahui dan ditanyakan ditulis lebih dulu, pakem saturasi keluaran dibatasi tegangan rel catu daya diterapkan pada wien bridge oscillator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wien bridge oscillator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wien bridge oscillator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk wien bridge oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian wien bridge oscillator dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian wien bridge oscillator dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada wien bridge oscillator ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tanah virtual: V+ hampir sama dengan V- pada op-amp ideal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian model teoretis untuk wien bridge oscillator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wien bridge oscillator tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk wien bridge oscillator</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung wien bridge oscillator pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Unsur istilah yang menyusunnya (wien bridge oscillator) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk wien bridge oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: gain besar menukar bandwidth yang lebih sempit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk wien bridge oscillator diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem saturasi keluaran dibatasi tegangan rel catu daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk wien bridge oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar wien bridge oscillator") dan subbab berikutnya ("Penerapan wien bridge oscillator pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan wien bridge oscillator pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan model teoretis untuk wien bridge oscillator dengan pakem filter aktif memadukan op-amp dengan jaringan RC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan wien bridge oscillator pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian model teoretis untuk wien bridge oscillator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wien bridge oscillator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan wien bridge oscillator pada kasus nyata dalam model teoretis untuk wien bridge oscillator</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; dimensi hitung terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Pembaca dikenalkan pada kosakata pokoknya — wien bridge oscillator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk wien bridge oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: gain besar menukar bandwidth yang lebih sempit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk wien bridge oscillator diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem penguat non-inverting: gain = 1 + R2/R1, sefasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk wien bridge oscillator. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung wien bridge oscillator") dan subbab berikutnya ("Pertanyaan terbuka terkait wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan model teoretis untuk wien bridge oscillator dengan pakem voltage follower: gain satu, impedansi masukan sangat tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada wien bridge oscillator, kekeliruan khas pembaca adalah tertukar antara wien bridge oscillator dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian model teoretis untuk wien bridge oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wien bridge oscillator dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait wien bridge oscillator dalam model teoretis untuk wien bridge oscillator</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wien bridge oscillator, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — wien bridge oscillator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk wien bridge oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: voltage follower: gain satu, impedansi masukan sangat tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wien bridge oscillator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wien bridge oscillator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk wien bridge oscillator yang memuat wien bridge oscillator: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat diterapkan pada wien bridge oscillator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wien bridge oscillator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wien bridge oscillator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk wien bridge oscillator. Ruang subbab sebelumnya ("Penerapan wien bridge oscillator pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan wien bridge oscillator pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian model teoretis untuk wien bridge oscillator. Pada akhir subbab, pembaca sanggup membedakan wien bridge oscillator dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk wien bridge oscillator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wien bridge oscillator dalam model teoretis untuk wien bridge oscillator</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; kerangka kerja terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wien bridge oscillator, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk wien bridge oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: voltage follower: gain satu, impedansi masukan sangat tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wien bridge oscillator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wien bridge oscillator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk wien bridge oscillator yang memuat wien bridge oscillator: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat non-inverting: gain = 1 + R2/R1, sefasa diterapkan pada wien bridge oscillator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wien bridge oscillator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wien bridge oscillator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk wien bridge oscillator. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk wien bridge oscillator untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem saturasi keluaran dibatasi tegangan rel catu daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah; Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple; Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata; Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem voltage follower: gain satu, impedansi masukan sangat tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain besar menukar bandwidth yang lebih sempit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: saturasi keluaran dibatasi tegangan rel catu daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah") dan subbab berikutnya ("Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem gain besar menukar bandwidth yang lebih sempit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada kasus nyata pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: gain besar menukar bandwidth yang lebih sempit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem penguat non-inverting: gain = 1 + R2/R1, sefasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem voltage follower: gain satu, impedansi masukan sangat tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, kekeliruan khas pembaca adalah tertukar antara low-pass/high-pass/band-pass filter aktif (Sallen-Key dan multiple, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key pada subbab ini</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: voltage follower: gain satu, impedansi masukan sangat tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem saturasi keluaran dibatasi tegangan rel catu daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; dimensi hitung terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Unsur istilah yang menyusunnya (low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem gain besar menukar bandwidth yang lebih sempit pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem saturasi keluaran dibatasi tegangan rel catu daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem gain besar menukar bandwidth yang lebih sempit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: saturasi keluaran dibatasi tegangan rel catu daya. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada wien bridge oscillator". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat non-inverting: gain = 1 + R2/R1, sefasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Parameter penentu dan sensitivitasnya pada wien bridge oscillator</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui pengertian wien bridge oscillator dan kedudukannya dalam bab ini; Mekanisme wien bridge oscillator langkah demi langkah; Batas keabsahan dan kegagalan model wien bridge oscillator; Sejarah singkat pemahaman tentang wien bridge oscillator. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada wien bridge oscillator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wien bridge oscillator dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada wien bridge oscillator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wien bridge oscillator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wien bridge oscillator dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Unsur istilah yang menyusunnya (wien bridge oscillator) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada wien bridge oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem voltage follower: gain satu, impedansi masukan sangat tinggi pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada wien bridge oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme wien bridge oscillator langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wien bridge oscillator meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada wien bridge oscillator. Ke depan, hasilnya diteruskan ke "Mekanisme wien bridge oscillator langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem gain besar menukar bandwidth yang lebih sempit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme wien bridge oscillator langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada wien bridge oscillator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wien bridge oscillator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme wien bridge oscillator langkah demi langkah dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: voltage follower: gain satu, impedansi masukan sangat tinggi. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem gain besar menukar bandwidth yang lebih sempit pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator. Ruang subbab sebelumnya ("Pengertian wien bridge oscillator dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian wien bridge oscillator dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem saturasi keluaran dibatasi tegangan rel catu daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada wien bridge oscillator rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada wien bridge oscillator. Pada akhir subbab, pembaca sanggup membedakan wien bridge oscillator dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator</li>
    <li>Pokok kegagalan model wien bridge oscillator pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — saturasi keluaran dibatasi tegangan rel catu daya. Unsur istilah yang menyusunnya (wien bridge oscillator) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada wien bridge oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: gain besar menukar bandwidth yang lebih sempit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada wien bridge oscillator diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem voltage follower: gain satu, impedansi masukan sangat tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator. Ruang subbab sebelumnya ("Mekanisme wien bridge oscillator langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme wien bridge oscillator langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada wien bridge oscillator dengan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada wien bridge oscillator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wien bridge oscillator tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang wien bridge oscillator dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem saturasi keluaran dibatasi tegangan rel catu daya pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model wien bridge oscillator") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem voltage follower: gain satu, impedansi masukan sangat tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada wien bridge oscillator. Pada akhir subbab, pembaca sanggup membedakan wien bridge oscillator dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam wien bridge oscillator dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; kerangka kerja terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: saturasi keluaran dibatasi tegangan rel catu daya. Unsur istilah yang menyusunnya (wien bridge oscillator) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada wien bridge oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem voltage follower: gain satu, impedansi masukan sangat tinggi pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang wien bridge oscillator") dan subbab berikutnya ("Sintesis sementara mengenai wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem gain besar menukar bandwidth yang lebih sempit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada wien bridge oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wien bridge oscillator dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wien bridge oscillator dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: gain besar menukar bandwidth yang lebih sempit. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: saturasi keluaran dibatasi tegangan rel catu daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem voltage follower: gain satu, impedansi masukan sangat tinggi pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada wien bridge oscillator. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada wien bridge oscillator untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah; Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata; Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple; Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple langkah demi langkah pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ke depan, hasilnya diteruskan ke "Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem voltage follower: gain satu, impedansi masukan sangat tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada kasus nyata pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem voltage follower: gain satu, impedansi masukan sangat tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, kekeliruan khas pembaca adalah tertukar antara low-pass/high-pass/band-pass filter aktif (Sallen-Key dan multiple, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pada akhir subbab, pembaca sanggup membedakan low-pass/high-pass/band-pass filter aktif (Sallen-Key dari multiple dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key pada subbab ini</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Unsur istilah yang menyusunnya (low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem voltage follower: gain satu, impedansi masukan sangat tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; kerangka kerja terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem saturasi keluaran dibatasi tegangan rel catu daya diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tanah virtual: V+ hampir sama dengan V- pada op-amp ideal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple untuk dipakai pada bab berikutnya, "Keterkaitan wien bridge oscillator dengan bahasan lain di buku ini". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem voltage follower: gain satu, impedansi masukan sangat tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Keterkaitan wien bridge oscillator dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui mekanisme wien bridge oscillator langkah demi langkah; Bukti, data, dan contoh pendukung wien bridge oscillator; Sejarah singkat pemahaman tentang wien bridge oscillator; Teknik pengukuran yang terkait dengan wien bridge oscillator. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan wien bridge oscillator dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme wien bridge oscillator langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wien bridge oscillator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme wien bridge oscillator langkah demi langkah dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wien bridge oscillator, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wien bridge oscillator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wien bridge oscillator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan wien bridge oscillator dengan bahasan lain di buku ini yang memuat wien bridge oscillator: diketahui dan ditanyakan ditulis lebih dulu, pakem voltage follower: gain satu, impedansi masukan sangat tinggi diterapkan pada wien bridge oscillator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wien bridge oscillator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wien bridge oscillator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wien bridge oscillator meletakkan bekal bagi seluruh rangkaian keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada wien bridge oscillator ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat non-inverting: gain = 1 + R2/R1, sefasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wien bridge oscillator dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung wien bridge oscillator pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Unsur istilah yang menyusunnya (wien bridge oscillator) diurai lebih dulu, sebab kekeliruan pada keterkaitan wien bridge oscillator dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: voltage follower: gain satu, impedansi masukan sangat tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem gain besar menukar bandwidth yang lebih sempit pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme wien bridge oscillator langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme wien bridge oscillator langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan wien bridge oscillator dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang wien bridge oscillator dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; kerangka kerja terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — saturasi keluaran dibatasi tegangan rel catu daya. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: gain besar menukar bandwidth yang lebih sempit. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan wien bridge oscillator dengan bahasan lain di buku ini diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem filter aktif memadukan op-amp dengan jaringan RC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung wien bridge oscillator") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan keterkaitan wien bridge oscillator dengan bahasan lain di buku ini dengan pakem voltage follower: gain satu, impedansi masukan sangat tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wien bridge oscillator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan wien bridge oscillator dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — penguat non-inverting: gain = 1 + R2/R1, sefasa. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan wien bridge oscillator dengan bahasan lain di buku ini diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang wien bridge oscillator") dan subbab berikutnya ("Sintesis sementara mengenai wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan keterkaitan wien bridge oscillator dengan bahasan lain di buku ini dengan pakem filter aktif memadukan op-amp dengan jaringan RC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada wien bridge oscillator, kekeliruan khas pembaca adalah tertukar antara wien bridge oscillator dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wien bridge oscillator dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wien bridge oscillator dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Pembaca dikenalkan pada kosakata pokoknya — wien bridge oscillator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan wien bridge oscillator dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: voltage follower: gain satu, impedansi masukan sangat tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan wien bridge oscillator dengan bahasan lain di buku ini diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem filter aktif memadukan op-amp dengan jaringan RC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan wien bridge oscillator dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan wien bridge oscillator dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami schmitt trigger". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan keterkaitan wien bridge oscillator dengan bahasan lain di buku ini dengan pakem saturasi keluaran dibatasi tegangan rel catu daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Perbandingan pendekatan dalam memahami schmitt trigger</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui mekanisme schmitt trigger langkah demi langkah; Penerapan schmitt trigger pada kasus nyata; Pertanyaan terbuka terkait schmitt trigger; Perbandingan dengan pendekatan lain dalam schmitt trigger. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami schmitt trigger sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme schmitt trigger langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian perbandingan pendekatan dalam memahami schmitt trigger. Pada akhir subbab, pembaca sanggup membedakan schmitt trigger dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami schmitt trigger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme schmitt trigger langkah demi langkah dalam perbandingan pendekatan dalam memahami schmitt trigger</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; dimensi hitung terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schmitt trigger, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — schmitt trigger — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami schmitt trigger, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: voltage follower: gain satu, impedansi masukan sangat tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schmitt trigger.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schmitt trigger, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami schmitt trigger yang memuat schmitt trigger: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat diterapkan pada schmitt trigger baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schmitt trigger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schmitt trigger, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan schmitt trigger pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, schmitt trigger meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami schmitt trigger. Ke depan, hasilnya diteruskan ke "Penerapan schmitt trigger pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem saturasi keluaran dibatasi tegangan rel catu daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada schmitt trigger ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (voltage follower: gain satu, impedansi masukan sangat tinggi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan schmitt trigger pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian perbandingan pendekatan dalam memahami schmitt trigger. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schmitt trigger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan schmitt trigger pada kasus nyata dalam perbandingan pendekatan dalam memahami schmitt trigger</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schmitt trigger, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Unsur istilah yang menyusunnya (schmitt trigger) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami schmitt trigger umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schmitt trigger.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schmitt trigger, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami schmitt trigger yang memuat schmitt trigger: diketahui dan ditanyakan ditulis lebih dulu, pakem filter aktif memadukan op-amp dengan jaringan RC diterapkan pada schmitt trigger baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schmitt trigger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schmitt trigger, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme schmitt trigger langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme schmitt trigger langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada schmitt trigger ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat non-inverting: gain = 1 + R2/R1, sefasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian perbandingan pendekatan dalam memahami schmitt trigger. Pada akhir subbab, pembaca sanggup membedakan schmitt trigger dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami schmitt trigger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait schmitt trigger dalam perbandingan pendekatan dalam memahami schmitt trigger</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; dimensi hitung terkait: filter aktif memadukan op-amp dengan jaringan RC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schmitt trigger sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: gain besar menukar bandwidth yang lebih sempit. Unsur istilah yang menyusunnya (schmitt trigger) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami schmitt trigger umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schmitt trigger diringkas oleh pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schmitt trigger pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schmitt trigger dari awal sampai akhir: rumusan soal, penerapan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa pada schmitt trigger, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schmitt trigger yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schmitt trigger dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan schmitt trigger pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan schmitt trigger pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schmitt trigger sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian perbandingan pendekatan dalam memahami schmitt trigger. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai schmitt trigger — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam schmitt trigger dalam perbandingan pendekatan dalam memahami schmitt trigger</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schmitt trigger sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Unsur istilah yang menyusunnya (schmitt trigger) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami schmitt trigger umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schmitt trigger diringkas oleh pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schmitt trigger pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schmitt trigger dari awal sampai akhir: rumusan soal, penerapan pakem filter aktif memadukan op-amp dengan jaringan RC pada schmitt trigger, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schmitt trigger yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schmitt trigger dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait schmitt trigger") dan subbab berikutnya ("Sintesis sementara mengenai schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem saturasi keluaran dibatasi tegangan rel catu daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schmitt trigger sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian perbandingan pendekatan dalam memahami schmitt trigger. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schmitt trigger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai schmitt trigger dalam perbandingan pendekatan dalam memahami schmitt trigger</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schmitt trigger sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Pembaca dikenalkan pada kosakata pokoknya — schmitt trigger — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami schmitt trigger, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schmitt trigger diringkas oleh pakem kelompok berikut: filter aktif memadukan op-amp dengan jaringan RC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schmitt trigger pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schmitt trigger dari awal sampai akhir: rumusan soal, penerapan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa pada schmitt trigger, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schmitt trigger yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schmitt trigger dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami schmitt trigger. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami schmitt trigger untuk dipakai pada bab berikutnya, "Teknik analisis terkait schmitt trigger". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schmitt trigger sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Teknik analisis terkait schmitt trigger</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui bukti, data, dan contoh pendukung schmitt trigger; Batas keabsahan dan kegagalan model schmitt trigger; Salah tafsir yang lazim mengenai schmitt trigger; Sejarah singkat pemahaman tentang schmitt trigger. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait schmitt trigger sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian teknik analisis terkait schmitt trigger. Pada akhir subbab, pembaca sanggup membedakan schmitt trigger dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait schmitt trigger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait schmitt trigger</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung schmitt trigger pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; kerangka kerja terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schmitt trigger, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Unsur istilah yang menyusunnya (schmitt trigger) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait schmitt trigger umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schmitt trigger.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schmitt trigger, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait schmitt trigger yang memuat schmitt trigger: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat diterapkan pada schmitt trigger baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schmitt trigger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schmitt trigger, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait schmitt trigger. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, schmitt trigger meletakkan bekal bagi seluruh rangkaian teknik analisis terkait schmitt trigger. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem gain besar menukar bandwidth yang lebih sempit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian teknik analisis terkait schmitt trigger. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok schmitt trigger tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait schmitt trigger</li>
    <li>Pokok kegagalan model schmitt trigger pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; kerangka kerja terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schmitt trigger, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Istilah penyusunnya — schmitt trigger — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait schmitt trigger. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schmitt trigger.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schmitt trigger, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait schmitt trigger yang memuat schmitt trigger: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat non-inverting: gain = 1 + R2/R1, sefasa diterapkan pada schmitt trigger baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schmitt trigger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schmitt trigger, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung schmitt trigger") dan subbab berikutnya ("Salah tafsir yang lazim mengenai schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem filter aktif memadukan op-amp dengan jaringan RC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian teknik analisis terkait schmitt trigger. Pada akhir subbab, pembaca sanggup membedakan schmitt trigger dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait schmitt trigger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai schmitt trigger dalam teknik analisis terkait schmitt trigger</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schmitt trigger, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Pembaca dikenalkan pada kosakata pokoknya — schmitt trigger — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait schmitt trigger, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schmitt trigger.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schmitt trigger, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait schmitt trigger yang memuat schmitt trigger: diketahui dan ditanyakan ditulis lebih dulu, pakem voltage follower: gain satu, impedansi masukan sangat tinggi diterapkan pada schmitt trigger baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schmitt trigger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schmitt trigger, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait schmitt trigger. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model schmitt trigger") dan subbab berikutnya ("Sejarah singkat pemahaman tentang schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat non-inverting: gain = 1 + R2/R1, sefasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada schmitt trigger ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain besar menukar bandwidth yang lebih sempit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian teknik analisis terkait schmitt trigger. Pada akhir subbab, pembaca sanggup membedakan schmitt trigger dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait schmitt trigger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang schmitt trigger dalam teknik analisis terkait schmitt trigger</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; dimensi hitung terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schmitt trigger sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: saturasi keluaran dibatasi tegangan rel catu daya. Pembaca dikenalkan pada kosakata pokoknya — schmitt trigger — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait schmitt trigger, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schmitt trigger diringkas oleh pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schmitt trigger pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schmitt trigger dari awal sampai akhir: rumusan soal, penerapan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat pada schmitt trigger, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schmitt trigger yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schmitt trigger dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait schmitt trigger. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai schmitt trigger") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schmitt trigger sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian teknik analisis terkait schmitt trigger. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schmitt trigger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam schmitt trigger dalam teknik analisis terkait schmitt trigger</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; kerangka kerja terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schmitt trigger, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: saturasi keluaran dibatasi tegangan rel catu daya. Pembaca dikenalkan pada kosakata pokoknya — schmitt trigger — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait schmitt trigger, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schmitt trigger.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schmitt trigger, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait schmitt trigger yang memuat schmitt trigger: diketahui dan ditanyakan ditulis lebih dulu, pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal diterapkan pada schmitt trigger baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schmitt trigger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schmitt trigger, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang schmitt trigger") dan subbab berikutnya ("Sintesis sementara mengenai schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem voltage follower: gain satu, impedansi masukan sangat tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian teknik analisis terkait schmitt trigger. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok schmitt trigger tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai schmitt trigger dalam teknik analisis terkait schmitt trigger</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schmitt trigger sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: gain besar menukar bandwidth yang lebih sempit. Istilah penyusunnya — schmitt trigger — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait schmitt trigger. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schmitt trigger diringkas oleh pakem kelompok berikut: saturasi keluaran dibatasi tegangan rel catu daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schmitt trigger pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schmitt trigger dari awal sampai akhir: rumusan soal, penerapan pakem voltage follower: gain satu, impedansi masukan sangat tinggi pada schmitt trigger, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schmitt trigger yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schmitt trigger dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait schmitt trigger untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang wien bridge oscillator". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem filter aktif memadukan op-amp dengan jaringan RC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schmitt trigger sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Salah tafsir yang lazim tentang wien bridge oscillator</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui penerapan wien bridge oscillator pada kasus nyata; Salah tafsir yang lazim mengenai wien bridge oscillator; Pertanyaan terbuka terkait wien bridge oscillator; Sejarah singkat pemahaman tentang wien bridge oscillator. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang wien bridge oscillator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan wien bridge oscillator pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian salah tafsir yang lazim tentang wien bridge oscillator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wien bridge oscillator tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan wien bridge oscillator pada kasus nyata dalam salah tafsir yang lazim tentang wien bridge oscillator</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; dimensi hitung terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Unsur istilah yang menyusunnya (wien bridge oscillator) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang wien bridge oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: filter aktif memadukan op-amp dengan jaringan RC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem saturasi keluaran dibatasi tegangan rel catu daya pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang wien bridge oscillator. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wien bridge oscillator meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang wien bridge oscillator. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem gain besar menukar bandwidth yang lebih sempit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada wien bridge oscillator rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang wien bridge oscillator. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem filter aktif memadukan op-amp dengan jaringan RC, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian salah tafsir yang lazim tentang wien bridge oscillator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wien bridge oscillator tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai wien bridge oscillator dalam salah tafsir yang lazim tentang wien bridge oscillator</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; dimensi hitung terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — gain besar menukar bandwidth yang lebih sempit. Pembaca dikenalkan pada kosakata pokoknya — wien bridge oscillator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang wien bridge oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: filter aktif memadukan op-amp dengan jaringan RC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang wien bridge oscillator diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem voltage follower: gain satu, impedansi masukan sangat tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang wien bridge oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan wien bridge oscillator pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan wien bridge oscillator pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang wien bridge oscillator dengan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada wien bridge oscillator, kekeliruan khas pembaca adalah tertukar antara wien bridge oscillator dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian salah tafsir yang lazim tentang wien bridge oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wien bridge oscillator dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait wien bridge oscillator dalam salah tafsir yang lazim tentang wien bridge oscillator</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wien bridge oscillator, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Unsur istilah yang menyusunnya (wien bridge oscillator) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang wien bridge oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wien bridge oscillator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wien bridge oscillator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang wien bridge oscillator yang memuat wien bridge oscillator: diketahui dan ditanyakan ditulis lebih dulu, pakem filter aktif memadukan op-amp dengan jaringan RC diterapkan pada wien bridge oscillator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wien bridge oscillator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wien bridge oscillator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang wien bridge oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai wien bridge oscillator") dan subbab berikutnya ("Sejarah singkat pemahaman tentang wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem gain besar menukar bandwidth yang lebih sempit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian salah tafsir yang lazim tentang wien bridge oscillator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wien bridge oscillator tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang wien bridge oscillator dalam salah tafsir yang lazim tentang wien bridge oscillator</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wien bridge oscillator, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Pembaca dikenalkan pada kosakata pokoknya — wien bridge oscillator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang wien bridge oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wien bridge oscillator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wien bridge oscillator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang wien bridge oscillator yang memuat wien bridge oscillator: diketahui dan ditanyakan ditulis lebih dulu, pakem saturasi keluaran dibatasi tegangan rel catu daya diterapkan pada wien bridge oscillator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wien bridge oscillator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wien bridge oscillator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang wien bridge oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait wien bridge oscillator") dan subbab berikutnya ("Sintesis sementara mengenai wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem voltage follower: gain satu, impedansi masukan sangat tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian salah tafsir yang lazim tentang wien bridge oscillator. Pada akhir subbab, pembaca sanggup membedakan wien bridge oscillator dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang wien bridge oscillator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wien bridge oscillator dalam salah tafsir yang lazim tentang wien bridge oscillator</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: voltage follower: gain satu, impedansi masukan sangat tinggi. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang wien bridge oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang wien bridge oscillator. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang wien bridge oscillator untuk dipakai pada bab berikutnya, "Pendalaman: integrator/derivative". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem saturasi keluaran dibatasi tegangan rel catu daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pendalaman: integrator/derivative</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui mekanisme integrator/derivative langkah demi langkah; Bukti, data, dan contoh pendukung integrator/derivative; Batas keabsahan dan kegagalan model integrator/derivative; Salah tafsir yang lazim mengenai integrator/derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: integrator/derivative sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme integrator/derivative langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pendalaman: integrator/derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrator/derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme integrator/derivative langkah demi langkah dalam pendalaman: integrator/derivative</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrator/derivative dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — voltage follower: gain satu, impedansi masukan sangat tinggi. Istilah penyusunnya — integrator/derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: integrator/derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrator/derivative bertumpu pada pakem kelompok ini: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrator/derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: integrator/derivative diambil kasus yang memuat integrator/derivative, lalu integrator/derivative dikerjakan mengikuti pakem penguat non-inverting: gain = 1 + R2/R1, sefasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrator/derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrator/derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: integrator/derivative. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, integrator/derivative meletakkan bekal bagi seluruh rangkaian pendalaman: integrator/derivative. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: integrator/derivative dengan pakem gain besar menukar bandwidth yang lebih sempit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada integrator/derivative, kekeliruan khas pembaca adalah tertukar antara integrator/derivative dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pendalaman: integrator/derivative. Pada akhir subbab, pembaca sanggup membedakan integrator/derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: integrator/derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: integrator/derivative</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung integrator/derivative pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrator/derivative sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: gain besar menukar bandwidth yang lebih sempit. Istilah penyusunnya — integrator/derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: integrator/derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrator/derivative diringkas oleh pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrator/derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrator/derivative dari awal sampai akhir: rumusan soal, penerapan pakem voltage follower: gain satu, impedansi masukan sangat tinggi pada integrator/derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrator/derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrator/derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: integrator/derivative. Ruang subbab sebelumnya ("Mekanisme integrator/derivative langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme integrator/derivative langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrator/derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pendalaman: integrator/derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrator/derivative dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: integrator/derivative</li>
    <li>Pokok kegagalan model integrator/derivative pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrator/derivative sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — integrator/derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: integrator/derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrator/derivative diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrator/derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrator/derivative dari awal sampai akhir: rumusan soal, penerapan pakem voltage follower: gain satu, impedansi masukan sangat tinggi pada integrator/derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrator/derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrator/derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: integrator/derivative. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung integrator/derivative") dan subbab berikutnya ("Salah tafsir yang lazim mengenai integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrator/derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pendalaman: integrator/derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrator/derivative dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai integrator/derivative dalam pendalaman: integrator/derivative</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrator/derivative, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Unsur istilah yang menyusunnya (integrator/derivative) diurai lebih dulu, sebab kekeliruan pada pendalaman: integrator/derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrator/derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrator/derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: integrator/derivative yang memuat integrator/derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat non-inverting: gain = 1 + R2/R1, sefasa diterapkan pada integrator/derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrator/derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrator/derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: integrator/derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model integrator/derivative") dan subbab berikutnya ("Pertanyaan terbuka terkait integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem saturasi keluaran dibatasi tegangan rel catu daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada integrator/derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pendalaman: integrator/derivative. Pada akhir subbab, pembaca sanggup membedakan integrator/derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: integrator/derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait integrator/derivative dalam pendalaman: integrator/derivative</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrator/derivative dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Unsur istilah yang menyusunnya (integrator/derivative) diurai lebih dulu, sebab kekeliruan pada pendalaman: integrator/derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrator/derivative bertumpu pada pakem kelompok ini: penguat non-inverting: gain = 1 + R2/R1, sefasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrator/derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: integrator/derivative diambil kasus yang memuat integrator/derivative, lalu integrator/derivative dikerjakan mengikuti pakem saturasi keluaran dibatasi tegangan rel catu daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrator/derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrator/derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: integrator/derivative. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai integrator/derivative") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: integrator/derivative dengan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pendalaman: integrator/derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrator/derivative dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan integrator/derivative dalam pendalaman: integrator/derivative</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; kerangka kerja terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrator/derivative, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Unsur istilah yang menyusunnya (integrator/derivative) diurai lebih dulu, sebab kekeliruan pada pendalaman: integrator/derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: voltage follower: gain satu, impedansi masukan sangat tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrator/derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrator/derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: integrator/derivative yang memuat integrator/derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat non-inverting: gain = 1 + R2/R1, sefasa diterapkan pada integrator/derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrator/derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrator/derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: integrator/derivative. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait integrator/derivative") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem filter aktif memadukan op-amp dengan jaringan RC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada integrator/derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (voltage follower: gain satu, impedansi masukan sangat tinggi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pendalaman: integrator/derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrator/derivative dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrator/derivative dalam pendalaman: integrator/derivative</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrator/derivative sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Unsur istilah yang menyusunnya (integrator/derivative) diurai lebih dulu, sebab kekeliruan pada pendalaman: integrator/derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrator/derivative diringkas oleh pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrator/derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrator/derivative dari awal sampai akhir: rumusan soal, penerapan pakem voltage follower: gain satu, impedansi masukan sangat tinggi pada integrator/derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrator/derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrator/derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: integrator/derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: integrator/derivative untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada schmitt trigger". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrator/derivative sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Besaran dan hubungan kunci pada schmitt trigger</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui pengertian schmitt trigger dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar schmitt trigger; Mekanisme schmitt trigger langkah demi langkah; Bukti, data, dan contoh pendukung schmitt trigger. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada schmitt trigger sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian schmitt trigger dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian besaran dan hubungan kunci pada schmitt trigger. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai schmitt trigger — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian schmitt trigger dalam besaran dan hubungan kunci pada schmitt trigger</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schmitt trigger dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Unsur istilah yang menyusunnya (schmitt trigger) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada schmitt trigger umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schmitt trigger bertumpu pada pakem kelompok ini: voltage follower: gain satu, impedansi masukan sangat tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schmitt trigger dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada schmitt trigger diambil kasus yang memuat schmitt trigger, lalu schmitt trigger dikerjakan mengikuti pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schmitt trigger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schmitt trigger harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada schmitt trigger. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, schmitt trigger meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada schmitt trigger. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada schmitt trigger dengan pakem gain besar menukar bandwidth yang lebih sempit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian besaran dan hubungan kunci pada schmitt trigger. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schmitt trigger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada schmitt trigger</li>
    <li>Pokok hubungan dasar schmitt trigger pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; kerangka kerja terkait: filter aktif memadukan op-amp dengan jaringan RC</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schmitt trigger dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Istilah penyusunnya — schmitt trigger — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada schmitt trigger. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schmitt trigger bertumpu pada pakem kelompok ini: saturasi keluaran dibatasi tegangan rel catu daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schmitt trigger dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada schmitt trigger diambil kasus yang memuat schmitt trigger, lalu schmitt trigger dikerjakan mengikuti pakem penguat non-inverting: gain = 1 + R2/R1, sefasa sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schmitt trigger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schmitt trigger harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada schmitt trigger. Ruang subbab sebelumnya ("Pengertian schmitt trigger dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme schmitt trigger langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian schmitt trigger dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme schmitt trigger langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada schmitt trigger dengan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada schmitt trigger, kekeliruan khas pembaca adalah tertukar antara schmitt trigger dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme schmitt trigger langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian besaran dan hubungan kunci pada schmitt trigger. Pada akhir subbab, pembaca sanggup membedakan schmitt trigger dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada schmitt trigger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme schmitt trigger langkah demi langkah dalam besaran dan hubungan kunci pada schmitt trigger</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schmitt trigger dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Pembaca dikenalkan pada kosakata pokoknya — schmitt trigger — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada schmitt trigger, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schmitt trigger bertumpu pada pakem kelompok ini: penguat non-inverting: gain = 1 + R2/R1, sefasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schmitt trigger dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada schmitt trigger diambil kasus yang memuat schmitt trigger, lalu schmitt trigger dikerjakan mengikuti pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schmitt trigger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schmitt trigger harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada schmitt trigger. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar schmitt trigger") dan subbab berikutnya ("Bukti, data, dan contoh pendukung schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada schmitt trigger dengan pakem gain besar menukar bandwidth yang lebih sempit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada schmitt trigger, kekeliruan khas pembaca adalah tertukar antara schmitt trigger dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian besaran dan hubungan kunci pada schmitt trigger. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schmitt trigger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada schmitt trigger</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung schmitt trigger pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schmitt trigger sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — schmitt trigger — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada schmitt trigger. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schmitt trigger diringkas oleh pakem kelompok berikut: voltage follower: gain satu, impedansi masukan sangat tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schmitt trigger pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schmitt trigger dari awal sampai akhir: rumusan soal, penerapan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat pada schmitt trigger, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schmitt trigger yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schmitt trigger dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme schmitt trigger langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme schmitt trigger langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schmitt trigger sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian besaran dan hubungan kunci pada schmitt trigger. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai schmitt trigger — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai schmitt trigger dalam besaran dan hubungan kunci pada schmitt trigger</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schmitt trigger dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — voltage follower: gain satu, impedansi masukan sangat tinggi. Istilah penyusunnya — schmitt trigger — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada schmitt trigger. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schmitt trigger bertumpu pada pakem kelompok ini: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schmitt trigger dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada schmitt trigger diambil kasus yang memuat schmitt trigger, lalu schmitt trigger dikerjakan mengikuti pakem filter aktif memadukan op-amp dengan jaringan RC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schmitt trigger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schmitt trigger harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada schmitt trigger. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung schmitt trigger") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada schmitt trigger dengan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada schmitt trigger, kekeliruan khas pembaca adalah tertukar antara schmitt trigger dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian besaran dan hubungan kunci pada schmitt trigger. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai schmitt trigger — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan schmitt trigger dalam besaran dan hubungan kunci pada schmitt trigger</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; kerangka kerja terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schmitt trigger dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — voltage follower: gain satu, impedansi masukan sangat tinggi. Istilah penyusunnya — schmitt trigger — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada schmitt trigger. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schmitt trigger bertumpu pada pakem kelompok ini: saturasi keluaran dibatasi tegangan rel catu daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schmitt trigger dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada schmitt trigger diambil kasus yang memuat schmitt trigger, lalu schmitt trigger dikerjakan mengikuti pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schmitt trigger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schmitt trigger harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai schmitt trigger") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada schmitt trigger dengan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada schmitt trigger, kekeliruan khas pembaca adalah tertukar antara schmitt trigger dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian besaran dan hubungan kunci pada schmitt trigger. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schmitt trigger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam schmitt trigger dalam besaran dan hubungan kunci pada schmitt trigger</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; kerangka kerja terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schmitt trigger dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — penguat non-inverting: gain = 1 + R2/R1, sefasa. Istilah penyusunnya — schmitt trigger — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada schmitt trigger. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schmitt trigger bertumpu pada pakem kelompok ini: saturasi keluaran dibatasi tegangan rel catu daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schmitt trigger dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada schmitt trigger diambil kasus yang memuat schmitt trigger, lalu schmitt trigger dikerjakan mengikuti pakem gain besar menukar bandwidth yang lebih sempit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schmitt trigger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schmitt trigger harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada schmitt trigger. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada schmitt trigger untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar integrator/derivative". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada schmitt trigger dengan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pertanyaan terbuka seputar integrator/derivative</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui besaran penentu dan hubungan dasar integrator/derivative; Mekanisme integrator/derivative langkah demi langkah; Penerapan integrator/derivative pada kasus nyata; Batas keabsahan dan kegagalan model integrator/derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar integrator/derivative sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pertanyaan terbuka seputar integrator/derivative. Pada akhir subbab, pembaca sanggup membedakan integrator/derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar integrator/derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar integrator/derivative</li>
    <li>Pokok hubungan dasar integrator/derivative pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrator/derivative, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Istilah penyusunnya — integrator/derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar integrator/derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrator/derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrator/derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar integrator/derivative yang memuat integrator/derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem voltage follower: gain satu, impedansi masukan sangat tinggi diterapkan pada integrator/derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrator/derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrator/derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar integrator/derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme integrator/derivative langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, integrator/derivative meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar integrator/derivative. Ke depan, hasilnya diteruskan ke "Mekanisme integrator/derivative langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat non-inverting: gain = 1 + R2/R1, sefasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada integrator/derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme integrator/derivative langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pertanyaan terbuka seputar integrator/derivative. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai integrator/derivative — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme integrator/derivative langkah demi langkah dalam pertanyaan terbuka seputar integrator/derivative</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrator/derivative sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: penguat non-inverting: gain = 1 + R2/R1, sefasa. Pembaca dikenalkan pada kosakata pokoknya — integrator/derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar integrator/derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrator/derivative diringkas oleh pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrator/derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrator/derivative dari awal sampai akhir: rumusan soal, penerapan pakem saturasi keluaran dibatasi tegangan rel catu daya pada integrator/derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrator/derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrator/derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar integrator/derivative. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar integrator/derivative") dan subbab berikutnya ("Penerapan integrator/derivative pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan integrator/derivative pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem voltage follower: gain satu, impedansi masukan sangat tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrator/derivative sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada integrator/derivative rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar integrator/derivative. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain besar menukar bandwidth yang lebih sempit, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan integrator/derivative pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pertanyaan terbuka seputar integrator/derivative. Pada akhir subbab, pembaca sanggup membedakan integrator/derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar integrator/derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan integrator/derivative pada kasus nyata dalam pertanyaan terbuka seputar integrator/derivative</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrator/derivative, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Istilah penyusunnya — integrator/derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar integrator/derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrator/derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrator/derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar integrator/derivative yang memuat integrator/derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat non-inverting: gain = 1 + R2/R1, sefasa diterapkan pada integrator/derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrator/derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrator/derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar integrator/derivative. Ruang subbab sebelumnya ("Mekanisme integrator/derivative langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme integrator/derivative langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada integrator/derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain besar menukar bandwidth yang lebih sempit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pertanyaan terbuka seputar integrator/derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrator/derivative dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar integrator/derivative</li>
    <li>Pokok kegagalan model integrator/derivative pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrator/derivative sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Pembaca dikenalkan pada kosakata pokoknya — integrator/derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar integrator/derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrator/derivative diringkas oleh pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrator/derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrator/derivative dari awal sampai akhir: rumusan soal, penerapan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa pada integrator/derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrator/derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrator/derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar integrator/derivative. Ruang subbab sebelumnya ("Penerapan integrator/derivative pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan integrator/derivative pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem filter aktif memadukan op-amp dengan jaringan RC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrator/derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pertanyaan terbuka seputar integrator/derivative. Pada akhir subbab, pembaca sanggup membedakan integrator/derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar integrator/derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait integrator/derivative dalam pertanyaan terbuka seputar integrator/derivative</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; kerangka kerja terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrator/derivative, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: penguat non-inverting: gain = 1 + R2/R1, sefasa. Unsur istilah yang menyusunnya (integrator/derivative) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar integrator/derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrator/derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrator/derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar integrator/derivative yang memuat integrator/derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem voltage follower: gain satu, impedansi masukan sangat tinggi diterapkan pada integrator/derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrator/derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrator/derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar integrator/derivative. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model integrator/derivative") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian pertanyaan terbuka seputar integrator/derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrator/derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrator/derivative dalam pertanyaan terbuka seputar integrator/derivative</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrator/derivative, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — integrator/derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar integrator/derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrator/derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrator/derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar integrator/derivative yang memuat integrator/derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem voltage follower: gain satu, impedansi masukan sangat tinggi diterapkan pada integrator/derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrator/derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrator/derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar integrator/derivative. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar integrator/derivative untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem saturasi keluaran dibatasi tegangan rel catu daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple; Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple; Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple; Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem gain besar menukar bandwidth yang lebih sempit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab berikutnya ("Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, kekeliruan khas pembaca adalah tertukar antara low-pass/high-pass/band-pass filter aktif (Sallen-Key dan multiple, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; kerangka kerja terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: penguat non-inverting: gain = 1 + R2/R1, sefasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem voltage follower: gain satu, impedansi masukan sangat tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; kerangka kerja terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem gain besar menukar bandwidth yang lebih sempit pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem voltage follower: gain satu, impedansi masukan sangat tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pada akhir subbab, pembaca sanggup membedakan low-pass/high-pass/band-pass filter aktif (Sallen-Key dari multiple dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem voltage follower: gain satu, impedansi masukan sangat tinggi diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: voltage follower: gain satu, impedansi masukan sangat tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple untuk dipakai pada bab berikutnya, "Pendalaman: wien bridge oscillator". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pendalaman: wien bridge oscillator</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui bukti, data, dan contoh pendukung wien bridge oscillator; Salah tafsir yang lazim mengenai wien bridge oscillator; Pertanyaan terbuka terkait wien bridge oscillator; Teknik pengukuran yang terkait dengan wien bridge oscillator. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: wien bridge oscillator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian pendalaman: wien bridge oscillator. Pada akhir subbab, pembaca sanggup membedakan wien bridge oscillator dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: wien bridge oscillator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: wien bridge oscillator</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung wien bridge oscillator pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; kerangka kerja terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — wien bridge oscillator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: wien bridge oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: voltage follower: gain satu, impedansi masukan sangat tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: wien bridge oscillator diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: wien bridge oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wien bridge oscillator meletakkan bekal bagi seluruh rangkaian pendalaman: wien bridge oscillator. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: wien bridge oscillator dengan pakem gain besar menukar bandwidth yang lebih sempit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian pendalaman: wien bridge oscillator. Pada akhir subbab, pembaca sanggup membedakan wien bridge oscillator dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: wien bridge oscillator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai wien bridge oscillator dalam pendalaman: wien bridge oscillator</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — penguat non-inverting: gain = 1 + R2/R1, sefasa. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: wien bridge oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: saturasi keluaran dibatasi tegangan rel catu daya. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: wien bridge oscillator diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem filter aktif memadukan op-amp dengan jaringan RC sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: wien bridge oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung wien bridge oscillator") dan subbab berikutnya ("Pertanyaan terbuka terkait wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: wien bridge oscillator dengan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada wien bridge oscillator, kekeliruan khas pembaca adalah tertukar antara wien bridge oscillator dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian pendalaman: wien bridge oscillator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wien bridge oscillator tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait wien bridge oscillator dalam pendalaman: wien bridge oscillator</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: voltage follower: gain satu, impedansi masukan sangat tinggi. Unsur istilah yang menyusunnya (wien bridge oscillator) diurai lebih dulu, sebab kekeliruan pada pendalaman: wien bridge oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem saturasi keluaran dibatasi tegangan rel catu daya pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: wien bridge oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai wien bridge oscillator") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem gain besar menukar bandwidth yang lebih sempit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian pendalaman: wien bridge oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wien bridge oscillator dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan wien bridge oscillator dalam pendalaman: wien bridge oscillator</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; kerangka kerja terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: saturasi keluaran dibatasi tegangan rel catu daya. Pembaca dikenalkan pada kosakata pokoknya — wien bridge oscillator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: wien bridge oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem filter aktif memadukan op-amp dengan jaringan RC pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: wien bridge oscillator. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait wien bridge oscillator") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada wien bridge oscillator rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: wien bridge oscillator. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem gain besar menukar bandwidth yang lebih sempit, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian pendalaman: wien bridge oscillator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai wien bridge oscillator — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam wien bridge oscillator dalam pendalaman: wien bridge oscillator</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — wien bridge oscillator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: wien bridge oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: wien bridge oscillator. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan wien bridge oscillator") dan subbab berikutnya ("Sintesis sementara mengenai wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem saturasi keluaran dibatasi tegangan rel catu daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian pendalaman: wien bridge oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wien bridge oscillator dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wien bridge oscillator dalam pendalaman: wien bridge oscillator</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; kerangka kerja terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — voltage follower: gain satu, impedansi masukan sangat tinggi. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: wien bridge oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: wien bridge oscillator diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem gain besar menukar bandwidth yang lebih sempit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: wien bridge oscillator. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: wien bridge oscillator untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: wien bridge oscillator dengan pakem saturasi keluaran dibatasi tegangan rel catu daya; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah; Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata; Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple; Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: filter aktif memadukan op-amp dengan jaringan RC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab berikutnya ("Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ke depan, hasilnya diteruskan ke "Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pada akhir subbab, pembaca sanggup membedakan low-pass/high-pass/band-pass filter aktif (Sallen-Key dari multiple dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada kasus nyata pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem saturasi keluaran dibatasi tegangan rel catu daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tanah virtual: V+ hampir sama dengan V- pada op-amp ideal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key pada subbab ini</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: penguat non-inverting: gain = 1 + R2/R1, sefasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem gain besar menukar bandwidth yang lebih sempit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem voltage follower: gain satu, impedansi masukan sangat tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; kerangka kerja terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: penguat non-inverting: gain = 1 + R2/R1, sefasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem voltage follower: gain satu, impedansi masukan sangat tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Unsur istilah yang menyusunnya (low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem saturasi keluaran dibatasi tegangan rel catu daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple untuk dipakai pada bab berikutnya, "Model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem voltage follower: gain satu, impedansi masukan sangat tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui pengertian low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple; Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple; Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; dimensi hitung terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem voltage follower: gain satu, impedansi masukan sangat tinggi diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple meletakkan bekal bagi seluruh rangkaian model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem gain besar menukar bandwidth yang lebih sempit dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key pada subbab ini</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; dimensi hitung terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Unsur istilah yang menyusunnya (low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem voltage follower: gain satu, impedansi masukan sangat tinggi pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok low-pass/high-pass/band-pass filter aktif (Sallen-Key tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key pada subbab ini</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple bertumpu pada pakem kelompok ini: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diambil kasus yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key, lalu low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dikerjakan mengikuti pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data low-pass/high-pass/band-pass filter aktif (Sallen-Key dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dengan pakem voltage follower: gain satu, impedansi masukan sangat tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada kasus nyata pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem saturasi keluaran dibatasi tegangan rel catu daya diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") dan subbab berikutnya ("Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem voltage follower: gain satu, impedansi masukan sangat tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (penguat non-inverting: gain = 1 + R2/R1, sefasa); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai low-pass/high-pass/band-pass filter aktif (Sallen-Key — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; kerangka kerja terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus low-pass/high-pass/band-pass filter aktif (Sallen-Key dari awal sampai akhir: rumusan soal, penerapan pakem voltage follower: gain satu, impedansi masukan sangat tinggi pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data low-pass/high-pass/band-pass filter aktif (Sallen-Key yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem saturasi keluaran dibatasi tegangan rel catu daya; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple secara tepat dalam rangkaian model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil low-pass/high-pass/band-pass filter aktif (Sallen-Key dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan low-pass/high-pass/band-pass filter aktif (Sallen-Key dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple</li>
    <li>Pokok multiple pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; dimensi hitung terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — low-pass/high-pass/band-pass filter aktif (Sallen-Key; multiple — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple yang memuat low-pass/high-pass/band-pass filter aktif (Sallen-Key: diketahui dan ditanyakan ditulis lebih dulu, pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal diterapkan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada low-pass/high-pass/band-pass filter aktif (Sallen-Key diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple" sebagai bekal masuk; tanpa bekal itu, low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang wien bridge oscillator". Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada low-pass/high-pass/band-pass filter aktif (Sallen-Key, multiple ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (gain besar menukar bandwidth yang lebih sempit); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sejarah perkembangan pemahaman tentang wien bridge oscillator</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui pengertian wien bridge oscillator dan kedudukannya dalam bab ini; Mekanisme wien bridge oscillator langkah demi langkah; Bukti, data, dan contoh pendukung wien bridge oscillator; Perbandingan dengan pendekatan lain dalam wien bridge oscillator. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang wien bridge oscillator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian wien bridge oscillator dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang wien bridge oscillator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wien bridge oscillator tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian wien bridge oscillator dalam sejarah perkembangan pemahaman tentang wien bridge oscillator</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Pembaca dikenalkan pada kosakata pokoknya — wien bridge oscillator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang wien bridge oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: filter aktif memadukan op-amp dengan jaringan RC. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang wien bridge oscillator. Ruang subbab berikutnya ("Mekanisme wien bridge oscillator langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, wien bridge oscillator meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang wien bridge oscillator. Ke depan, hasilnya diteruskan ke "Mekanisme wien bridge oscillator langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem voltage follower: gain satu, impedansi masukan sangat tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme wien bridge oscillator langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang wien bridge oscillator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wien bridge oscillator tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme wien bridge oscillator langkah demi langkah dalam sejarah perkembangan pemahaman tentang wien bridge oscillator</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: voltage follower: gain satu, impedansi masukan sangat tinggi. Pembaca dikenalkan pada kosakata pokoknya — wien bridge oscillator — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang wien bridge oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem gain besar menukar bandwidth yang lebih sempit pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang wien bridge oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian wien bridge oscillator dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian wien bridge oscillator dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem filter aktif memadukan op-amp dengan jaringan RC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada wien bridge oscillator rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang wien bridge oscillator. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang wien bridge oscillator. Pada akhir subbab, pembaca sanggup membedakan wien bridge oscillator dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang wien bridge oscillator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang wien bridge oscillator</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung wien bridge oscillator pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti wien bridge oscillator sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: saturasi keluaran dibatasi tegangan rel catu daya. Istilah penyusunnya — wien bridge oscillator — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang wien bridge oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur wien bridge oscillator diringkas oleh pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi wien bridge oscillator pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus wien bridge oscillator dari awal sampai akhir: rumusan soal, penerapan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat pada wien bridge oscillator, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data wien bridge oscillator yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang wien bridge oscillator dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang wien bridge oscillator. Ruang subbab sebelumnya ("Mekanisme wien bridge oscillator langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme wien bridge oscillator langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem voltage follower: gain satu, impedansi masukan sangat tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil wien bridge oscillator sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang wien bridge oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil wien bridge oscillator dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam wien bridge oscillator dalam sejarah perkembangan pemahaman tentang wien bridge oscillator</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; kerangka kerja terkait: filter aktif memadukan op-amp dengan jaringan RC</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah wien bridge oscillator, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: penguat non-inverting: gain = 1 + R2/R1, sefasa. Unsur istilah yang menyusunnya (wien bridge oscillator) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang wien bridge oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: filter aktif memadukan op-amp dengan jaringan RC. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks wien bridge oscillator.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada wien bridge oscillator, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang wien bridge oscillator yang memuat wien bridge oscillator: diketahui dan ditanyakan ditulis lebih dulu, pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal diterapkan pada wien bridge oscillator baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada wien bridge oscillator diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada wien bridge oscillator, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang wien bridge oscillator. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung wien bridge oscillator") dan subbab berikutnya ("Sintesis sementara mengenai wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai wien bridge oscillator", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem saturasi keluaran dibatasi tegangan rel catu daya dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai wien bridge oscillator</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan wien bridge oscillator secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang wien bridge oscillator. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok wien bridge oscillator tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai wien bridge oscillator dalam sejarah perkembangan pemahaman tentang wien bridge oscillator</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: wien bridge oscillator dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Unsur istilah yang menyusunnya (wien bridge oscillator) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang wien bridge oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada wien bridge oscillator bertumpu pada pakem kelompok ini: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal wien bridge oscillator dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang wien bridge oscillator diambil kasus yang memuat wien bridge oscillator, lalu wien bridge oscillator dikerjakan mengikuti pakem saturasi keluaran dibatasi tegangan rel catu daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data wien bridge oscillator dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga wien bridge oscillator harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang wien bridge oscillator. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam wien bridge oscillator") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam wien bridge oscillator" sebagai bekal masuk; tanpa bekal itu, wien bridge oscillator kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang wien bridge oscillator untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan integrator/derivative". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang wien bridge oscillator dengan pakem voltage follower: gain satu, impedansi masukan sangat tinggi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Contoh penerapan gagasan integrator/derivative</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui pengertian integrator/derivative dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung integrator/derivative; Batas keabsahan dan kegagalan model integrator/derivative; Salah tafsir yang lazim mengenai integrator/derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan integrator/derivative sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian integrator/derivative dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian contoh penerapan gagasan integrator/derivative. Pada akhir subbab, pembaca sanggup membedakan integrator/derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan integrator/derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian integrator/derivative dalam contoh penerapan gagasan integrator/derivative</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrator/derivative sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Unsur istilah yang menyusunnya (integrator/derivative) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan integrator/derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrator/derivative diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrator/derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrator/derivative dari awal sampai akhir: rumusan soal, penerapan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat pada integrator/derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrator/derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrator/derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan integrator/derivative. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, integrator/derivative meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan integrator/derivative. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrator/derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian contoh penerapan gagasan integrator/derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrator/derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan integrator/derivative</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung integrator/derivative pada subbab ini</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; dimensi hitung terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrator/derivative, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: gain besar menukar bandwidth yang lebih sempit. Pembaca dikenalkan pada kosakata pokoknya — integrator/derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan integrator/derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrator/derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrator/derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan integrator/derivative yang memuat integrator/derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem saturasi keluaran dibatasi tegangan rel catu daya diterapkan pada integrator/derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrator/derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrator/derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan integrator/derivative. Ruang subbab sebelumnya ("Pengertian integrator/derivative dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian integrator/derivative dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian contoh penerapan gagasan integrator/derivative. Pada akhir subbab, pembaca sanggup membedakan integrator/derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan integrator/derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan integrator/derivative</li>
    <li>Pokok kegagalan model integrator/derivative pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrator/derivative dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Pembaca dikenalkan pada kosakata pokoknya — integrator/derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan integrator/derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrator/derivative bertumpu pada pakem kelompok ini: filter aktif memadukan op-amp dengan jaringan RC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrator/derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan integrator/derivative diambil kasus yang memuat integrator/derivative, lalu integrator/derivative dikerjakan mengikuti pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrator/derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrator/derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan integrator/derivative. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung integrator/derivative") dan subbab berikutnya ("Salah tafsir yang lazim mengenai integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan integrator/derivative dengan pakem gain besar menukar bandwidth yang lebih sempit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian contoh penerapan gagasan integrator/derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrator/derivative dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai integrator/derivative dalam contoh penerapan gagasan integrator/derivative</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; kerangka kerja terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrator/derivative, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Istilah penyusunnya — integrator/derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan integrator/derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: voltage follower: gain satu, impedansi masukan sangat tinggi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrator/derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrator/derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan integrator/derivative yang memuat integrator/derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat non-inverting: gain = 1 + R2/R1, sefasa diterapkan pada integrator/derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrator/derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrator/derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan integrator/derivative. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model integrator/derivative") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem filter aktif memadukan op-amp dengan jaringan RC dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada integrator/derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (voltage follower: gain satu, impedansi masukan sangat tinggi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian contoh penerapan gagasan integrator/derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrator/derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan integrator/derivative dalam contoh penerapan gagasan integrator/derivative</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrator/derivative sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — integrator/derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan integrator/derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrator/derivative diringkas oleh pakem kelompok berikut: saturasi keluaran dibatasi tegangan rel catu daya. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrator/derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrator/derivative dari awal sampai akhir: rumusan soal, penerapan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal pada integrator/derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrator/derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrator/derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan integrator/derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan integrator/derivative untuk dipakai pada bab berikutnya, "Pendalaman: schmitt trigger". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrator/derivative sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada integrator/derivative rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam contoh penerapan gagasan integrator/derivative. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem saturasi keluaran dibatasi tegangan rel catu daya, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Pendalaman: schmitt trigger</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui pengertian schmitt trigger dan kedudukannya dalam bab ini; Mekanisme schmitt trigger langkah demi langkah; Bukti, data, dan contoh pendukung schmitt trigger; Penerapan schmitt trigger pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: schmitt trigger sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian schmitt trigger dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian pendalaman: schmitt trigger. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schmitt trigger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian schmitt trigger dalam pendalaman: schmitt trigger</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; dimensi hitung terkait: filter aktif memadukan op-amp dengan jaringan RC</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schmitt trigger dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Istilah penyusunnya — schmitt trigger — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: schmitt trigger. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schmitt trigger bertumpu pada pakem kelompok ini: filter aktif memadukan op-amp dengan jaringan RC. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schmitt trigger dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: schmitt trigger diambil kasus yang memuat schmitt trigger, lalu schmitt trigger dikerjakan mengikuti pakem saturasi keluaran dibatasi tegangan rel catu daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schmitt trigger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schmitt trigger harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: schmitt trigger. Ruang subbab berikutnya ("Mekanisme schmitt trigger langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, schmitt trigger meletakkan bekal bagi seluruh rangkaian pendalaman: schmitt trigger. Ke depan, hasilnya diteruskan ke "Mekanisme schmitt trigger langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: schmitt trigger dengan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme schmitt trigger langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian pendalaman: schmitt trigger. Pada akhir subbab, pembaca sanggup membedakan schmitt trigger dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: schmitt trigger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme schmitt trigger langkah demi langkah dalam pendalaman: schmitt trigger</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schmitt trigger dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — schmitt trigger — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: schmitt trigger, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schmitt trigger bertumpu pada pakem kelompok ini: penguat non-inverting: gain = 1 + R2/R1, sefasa. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schmitt trigger dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: schmitt trigger diambil kasus yang memuat schmitt trigger, lalu schmitt trigger dikerjakan mengikuti pakem gain besar menukar bandwidth yang lebih sempit sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schmitt trigger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schmitt trigger harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: schmitt trigger. Ruang subbab sebelumnya ("Pengertian schmitt trigger dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian schmitt trigger dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: schmitt trigger dengan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada schmitt trigger, kekeliruan khas pembaca adalah tertukar antara schmitt trigger dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian pendalaman: schmitt trigger. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schmitt trigger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: schmitt trigger</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung schmitt trigger pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schmitt trigger sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Unsur istilah yang menyusunnya (schmitt trigger) diurai lebih dulu, sebab kekeliruan pada pendalaman: schmitt trigger umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schmitt trigger diringkas oleh pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schmitt trigger pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schmitt trigger dari awal sampai akhir: rumusan soal, penerapan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa pada schmitt trigger, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schmitt trigger yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schmitt trigger dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: schmitt trigger. Ruang subbab sebelumnya ("Mekanisme schmitt trigger langkah demi langkah") dan subbab berikutnya ("Penerapan schmitt trigger pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme schmitt trigger langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan schmitt trigger pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem filter aktif memadukan op-amp dengan jaringan RC; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schmitt trigger sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan schmitt trigger pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian pendalaman: schmitt trigger. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai schmitt trigger — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan schmitt trigger pada kasus nyata dalam pendalaman: schmitt trigger</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; kerangka kerja terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: schmitt trigger dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — gain besar menukar bandwidth yang lebih sempit. Istilah penyusunnya — schmitt trigger — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: schmitt trigger. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada schmitt trigger bertumpu pada pakem kelompok ini: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal schmitt trigger dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: schmitt trigger diambil kasus yang memuat schmitt trigger, lalu schmitt trigger dikerjakan mengikuti pakem voltage follower: gain satu, impedansi masukan sangat tinggi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data schmitt trigger dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga schmitt trigger harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: schmitt trigger. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung schmitt trigger") dan subbab berikutnya ("Batas keabsahan dan kegagalan model schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan pendalaman: schmitt trigger dengan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada schmitt trigger, kekeliruan khas pembaca adalah tertukar antara schmitt trigger dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian pendalaman: schmitt trigger. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai schmitt trigger — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: schmitt trigger</li>
    <li>Pokok kegagalan model schmitt trigger pada subbab ini</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; kerangka kerja terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schmitt trigger, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Pembaca dikenalkan pada kosakata pokoknya — schmitt trigger — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: schmitt trigger, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schmitt trigger.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schmitt trigger, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: schmitt trigger yang memuat schmitt trigger: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat non-inverting: gain = 1 + R2/R1, sefasa diterapkan pada schmitt trigger baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schmitt trigger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schmitt trigger, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan schmitt trigger pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan schmitt trigger pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem voltage follower: gain satu, impedansi masukan sangat tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian pendalaman: schmitt trigger. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil schmitt trigger dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang schmitt trigger dalam pendalaman: schmitt trigger</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah schmitt trigger, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: gain besar menukar bandwidth yang lebih sempit. Istilah penyusunnya — schmitt trigger — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: schmitt trigger. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: penguat non-inverting: gain = 1 + R2/R1, sefasa. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks schmitt trigger.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada schmitt trigger, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: schmitt trigger yang memuat schmitt trigger: diketahui dan ditanyakan ditulis lebih dulu, pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat diterapkan pada schmitt trigger baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada schmitt trigger diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada schmitt trigger, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model schmitt trigger") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan schmitt trigger", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem voltage follower: gain satu, impedansi masukan sangat tinggi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan schmitt trigger</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan schmitt trigger secara tepat dalam rangkaian pendalaman: schmitt trigger. Pada akhir subbab, pembaca sanggup membedakan schmitt trigger dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: schmitt trigger.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan schmitt trigger dalam pendalaman: schmitt trigger</li>
    <li>Kerangka: gain besar menukar bandwidth yang lebih sempit; kerangka kerja terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti schmitt trigger sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Pembaca dikenalkan pada kosakata pokoknya — schmitt trigger — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: schmitt trigger, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur schmitt trigger diringkas oleh pakem kelompok berikut: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi schmitt trigger pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus schmitt trigger dari awal sampai akhir: rumusan soal, penerapan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa pada schmitt trigger, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data schmitt trigger yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang schmitt trigger dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: schmitt trigger dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang schmitt trigger") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang schmitt trigger" sebagai bekal masuk; tanpa bekal itu, schmitt trigger kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: schmitt trigger untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang integrator/derivative". Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem gain besar menukar bandwidth yang lebih sempit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil schmitt trigger sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada schmitt trigger rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: schmitt trigger. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Salah tafsir yang lazim tentang integrator/derivative</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui pengertian integrator/derivative dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar integrator/derivative; Mekanisme integrator/derivative langkah demi langkah; Batas keabsahan dan kegagalan model integrator/derivative. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang integrator/derivative sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian integrator/derivative dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang integrator/derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrator/derivative dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian integrator/derivative dalam salah tafsir yang lazim tentang integrator/derivative</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrator/derivative sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Istilah penyusunnya — integrator/derivative — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang integrator/derivative. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrator/derivative diringkas oleh pakem kelompok berikut: voltage follower: gain satu, impedansi masukan sangat tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrator/derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrator/derivative dari awal sampai akhir: rumusan soal, penerapan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal pada integrator/derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrator/derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrator/derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang integrator/derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, integrator/derivative meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang integrator/derivative. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrator/derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang integrator/derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrator/derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang integrator/derivative</li>
    <li>Pokok hubungan dasar integrator/derivative pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; kerangka kerja terkait: voltage follower: gain satu, impedansi masukan sangat tinggi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrator/derivative dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Pembaca dikenalkan pada kosakata pokoknya — integrator/derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang integrator/derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrator/derivative bertumpu pada pakem kelompok ini: voltage follower: gain satu, impedansi masukan sangat tinggi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrator/derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang integrator/derivative diambil kasus yang memuat integrator/derivative, lalu integrator/derivative dikerjakan mengikuti pakem saturasi keluaran dibatasi tegangan rel catu daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrator/derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrator/derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang integrator/derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian integrator/derivative dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme integrator/derivative langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian integrator/derivative dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme integrator/derivative langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang integrator/derivative dengan pakem filter aktif memadukan op-amp dengan jaringan RC; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada integrator/derivative, kekeliruan khas pembaca adalah tertukar antara integrator/derivative dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme integrator/derivative langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang integrator/derivative. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrator/derivative dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme integrator/derivative langkah demi langkah dalam salah tafsir yang lazim tentang integrator/derivative</li>
    <li>Kerangka: penguat non-inverting: gain = 1 + R2/R1, sefasa; dimensi hitung terkait: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrator/derivative, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: voltage follower: gain satu, impedansi masukan sangat tinggi. Pembaca dikenalkan pada kosakata pokoknya — integrator/derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang integrator/derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrator/derivative.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrator/derivative, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang integrator/derivative yang memuat integrator/derivative: diketahui dan ditanyakan ditulis lebih dulu, pakem filter aktif memadukan op-amp dengan jaringan RC diterapkan pada integrator/derivative baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrator/derivative diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrator/derivative, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang integrator/derivative. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar integrator/derivative") dan subbab berikutnya ("Batas keabsahan dan kegagalan model integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat non-inverting: gain = 1 + R2/R1, sefasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada integrator/derivative ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tanah virtual: V+ hampir sama dengan V- pada op-amp ideal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang integrator/derivative. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrator/derivative tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang integrator/derivative</li>
    <li>Pokok kegagalan model integrator/derivative pada subbab ini</li>
    <li>Kerangka: saturasi keluaran dibatasi tegangan rel catu daya; dimensi hitung terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrator/derivative sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — integrator/derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang integrator/derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrator/derivative diringkas oleh pakem kelompok berikut: gain besar menukar bandwidth yang lebih sempit. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrator/derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrator/derivative dari awal sampai akhir: rumusan soal, penerapan pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal pada integrator/derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrator/derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrator/derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang integrator/derivative. Ruang subbab sebelumnya ("Mekanisme integrator/derivative langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme integrator/derivative langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem voltage follower: gain satu, impedansi masukan sangat tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrator/derivative sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang integrator/derivative. Pada akhir subbab, pembaca sanggup membedakan integrator/derivative dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang integrator/derivative.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan integrator/derivative dalam salah tafsir yang lazim tentang integrator/derivative</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; kerangka kerja terkait: penguat non-inverting: gain = 1 + R2/R1, sefasa</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrator/derivative sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Pembaca dikenalkan pada kosakata pokoknya — integrator/derivative — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang integrator/derivative, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrator/derivative diringkas oleh pakem kelompok berikut: voltage follower: gain satu, impedansi masukan sangat tinggi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrator/derivative pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrator/derivative dari awal sampai akhir: rumusan soal, penerapan pakem filter aktif memadukan op-amp dengan jaringan RC pada integrator/derivative, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrator/derivative yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrator/derivative dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang integrator/derivative dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model integrator/derivative") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam integrator/derivative", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem gain besar menukar bandwidth yang lebih sempit; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrator/derivative sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada integrator/derivative rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang integrator/derivative. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem voltage follower: gain satu, impedansi masukan sangat tinggi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam integrator/derivative</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrator/derivative secara tepat dalam rangkaian salah tafsir yang lazim tentang integrator/derivative. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai integrator/derivative — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrator/derivative dalam salah tafsir yang lazim tentang integrator/derivative</li>
    <li>Kerangka: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat; dimensi hitung terkait: filter aktif memadukan op-amp dengan jaringan RC</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrator/derivative dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — voltage follower: gain satu, impedansi masukan sangat tinggi. Unsur istilah yang menyusunnya (integrator/derivative) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang integrator/derivative umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrator/derivative bertumpu pada pakem kelompok ini: penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrator/derivative dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang integrator/derivative diambil kasus yang memuat integrator/derivative, lalu integrator/derivative dikerjakan mengikuti pakem tanah virtual: V+ hampir sama dengan V- pada op-amp ideal sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrator/derivative dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrator/derivative harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang integrator/derivative. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan integrator/derivative") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan integrator/derivative" sebagai bekal masuk; tanpa bekal itu, integrator/derivative kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang integrator/derivative untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator". Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang integrator/derivative dengan pakem gain besar menukar bandwidth yang lebih sempit; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Op-Amp Aplikasi: Filter Aktif dan Oscillator" (Bidang Kelistrikan, cabang Elektronika, Semikonduktor, dan Mikroelektronika, kelompok Elektronika Analog dan Penguat). Isi bab bergerak melalui bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini; Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem gain besar menukar bandwidth yang lebih sempit diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat non-inverting: gain = 1 + R2/R1, sefasa dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: filter aktif memadukan op-amp dengan jaringan RC; kerangka kerja terkait: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem voltage follower: gain satu, impedansi masukan sangat tinggi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (tanah virtual: V+ hampir sama dengan V- pada op-amp ideal); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Elektronika, Semikonduktor, dan Mikroelektronika ditopang oleh pakem voltage follower: gain satu, impedansi masukan sangat tinggi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; dimensi hitung terkait: gain besar menukar bandwidth yang lebih sempit</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Elektronika Analog dan Penguat — filter aktif memadukan op-amp dengan jaringan RC. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem saturasi keluaran dibatasi tegangan rel catu daya sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Elektronika, Semikonduktor, dan Mikroelektronika, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator dengan pakem penguat non-inverting: gain = 1 + R2/R1, sefasa; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: voltage follower: gain satu, impedansi masukan sangat tinggi; kerangka kerja terkait: saturasi keluaran dibatasi tegangan rel catu daya</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Elektronika Analog dan Penguat: filter aktif memadukan op-amp dengan jaringan RC. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tanah virtual: V+ hampir sama dengan V- pada op-amp ideal. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem voltage follower: gain satu, impedansi masukan sangat tinggi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: op-Amp Aplikasi: Filter Aktif dan Oscillator. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Elektronika Analog dan Penguat. Pada peta cabang Elektronika, Semikonduktor, dan Mikroelektronika, pokok ini bertumpu pada pakem penguat inverting: gain = -Rf/Rin, berbalik fasa 180 derajat dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
