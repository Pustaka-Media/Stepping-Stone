<h1>Perawatan Berbasis Kondisi: Menutup Loop dengan PDM</h1>

<h2>Daftar Bab Buku 27</h2>

<p><strong>Batas Cakupan:</strong> Condition-based maintenance (CBM): arsitektur (deteksi → data → trigger → analisis → WO → aksi); integrasi output teknologi PDM (getaran, oli, termografi, ultrasonik → rumpun Perawatan Prediktif dan Condition Monitoring); penentuan trigger level dan alarm; follow-through dan verifikasi; kapan on-condition versus scheduled. TIDAK membahas teknologi pemantauan per teknologi (milik Buku 32–41 (Rekayasa Terapan dan Keandalan)), tidak membahas alarm management di sistem kontrol (milik rumpun PLC, SCADA, dan Otomasi Pabrik di Kontrol Mekatronika dan Robotika), dan tidak membahas statistik alarm (milik bidang 01 MATEMATIKA)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan peta dan kedudukan bahasan buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tujuh pertanyaan Moubray menuntun analisis RCM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: perawatan Berbasis Kondisi: Menutup Loop dengan PDM untuk dipakai pada bab berikutnya, "Bukti dan data mengenai kapan on-condition versus scheduled". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Bukti dan data mengenai kapan on-condition versus scheduled</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian kapan on-condition versus scheduled dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar kapan on-condition versus scheduled; Bukti, data, dan contoh pendukung kapan on-condition versus scheduled; Penerapan kapan on-condition versus scheduled pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai kapan on-condition versus scheduled sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian kapan on-condition versus scheduled dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian bukti dan data mengenai kapan on-condition versus scheduled. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan on-condition versus scheduled — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian kapan on-condition versus scheduled dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan on-condition versus scheduled sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (kapan on-condition versus scheduled) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kapan on-condition versus scheduled umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan on-condition versus scheduled diringkas oleh pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan on-condition versus scheduled pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan on-condition versus scheduled dari awal sampai akhir: rumusan soal, penerapan pakem run-to-failure sah untuk mode tanpa konsekuensi serius pada kapan on-condition versus scheduled, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan on-condition versus scheduled yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan on-condition versus scheduled dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kapan on-condition versus scheduled meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai kapan on-condition versus scheduled. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan on-condition versus scheduled sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian bukti dan data mengenai kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Pokok hubungan dasar kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan on-condition versus scheduled sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (kapan on-condition versus scheduled) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kapan on-condition versus scheduled umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan on-condition versus scheduled diringkas oleh pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan on-condition versus scheduled pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan on-condition versus scheduled dari awal sampai akhir: rumusan soal, penerapan pakem run-to-failure sah untuk mode tanpa konsekuensi serius pada kapan on-condition versus scheduled, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan on-condition versus scheduled yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan on-condition versus scheduled dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Pengertian kapan on-condition versus scheduled dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian kapan on-condition versus scheduled dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan on-condition versus scheduled sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kapan on-condition versus scheduled rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai kapan on-condition versus scheduled. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tujuh pertanyaan Moubray menuntun analisis RCM, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian bukti dan data mengenai kapan on-condition versus scheduled. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan on-condition versus scheduled tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (kapan on-condition versus scheduled) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai kapan on-condition versus scheduled umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem RCM mulai dari fungsi, bukan dari komponen diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kapan on-condition versus scheduled") dan subbab berikutnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kapan on-condition versus scheduled pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan kapan on-condition versus scheduled pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian bukti dan data mengenai kapan on-condition versus scheduled. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan on-condition versus scheduled tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan on-condition versus scheduled pada kasus nyata dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan on-condition versus scheduled sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan on-condition versus scheduled diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan on-condition versus scheduled pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan on-condition versus scheduled dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada kapan on-condition versus scheduled, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan on-condition versus scheduled yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan on-condition versus scheduled dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan on-condition versus scheduled sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kapan on-condition versus scheduled rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai kapan on-condition versus scheduled. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem run-to-failure sah untuk mode tanpa konsekuensi serius, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian bukti dan data mengenai kapan on-condition versus scheduled. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan on-condition versus scheduled — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan on-condition versus scheduled dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — kapan on-condition versus scheduled — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai kapan on-condition versus scheduled, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem tujuh pertanyaan Moubray menuntun analisis RCM diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kapan on-condition versus scheduled pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem perawatan intrusif berlebih justru dapat memicu cacat baru dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian bukti dan data mengenai kapan on-condition versus scheduled. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan on-condition versus scheduled tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled dalam bukti dan data mengenai kapan on-condition versus scheduled</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — kapan on-condition versus scheduled — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai kapan on-condition versus scheduled, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai kapan on-condition versus scheduled untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tujuh pertanyaan Moubray menuntun analisis RCM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi; Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah; Batas keabsahan dan kegagalan model integrasi output teknologi PDM (getaran, oli, termografi; Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Pada akhir subbab, pembaca sanggup membedakan integrasi output teknologi PDM (getaran dari termografi dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok hubungan dasar integrasi output teknologi PDM (getaran pada subbab ini</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrasi output teknologi PDM (getaran, oli, termografi sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Istilah penyusunnya — integrasi output teknologi PDM (getaran; termografi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrasi output teknologi PDM (getaran, oli, termografi diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrasi output teknologi PDM (getaran, oli, termografi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrasi output teknologi PDM (getaran dari awal sampai akhir: rumusan soal, penerapan pakem run-to-failure sah untuk mode tanpa konsekuensi serius pada integrasi output teknologi PDM (getaran, oli, termografi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrasi output teknologi PDM (getaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrasi output teknologi PDM (getaran, oli, termografi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab berikutnya ("Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, integrasi output teknologi PDM (getaran, oli, termografi meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Ke depan, hasilnya diteruskan ke "Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrasi output teknologi PDM (getaran, oli, termografi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada integrasi output teknologi PDM (getaran, oli, termografi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RCM mulai dari fungsi, bukan dari komponen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrasi output teknologi PDM (getaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme integrasi output teknologi PDM (getaran dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrasi output teknologi PDM (getaran, oli, termografi sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: RCM mulai dari fungsi, bukan dari komponen. Istilah penyusunnya — integrasi output teknologi PDM (getaran; termografi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrasi output teknologi PDM (getaran, oli, termografi diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrasi output teknologi PDM (getaran, oli, termografi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrasi output teknologi PDM (getaran dari awal sampai akhir: rumusan soal, penerapan pakem run-to-failure sah untuk mode tanpa konsekuensi serius pada integrasi output teknologi PDM (getaran, oli, termografi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrasi output teknologi PDM (getaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrasi output teknologi PDM (getaran, oli, termografi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Batas keabsahan dan kegagalan model integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrasi output teknologi PDM (getaran, oli, termografi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada integrasi output teknologi PDM (getaran, oli, termografi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai integrasi output teknologi PDM (getaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok kegagalan model integrasi output teknologi PDM (getaran pada subbab ini</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — integrasi output teknologi PDM (getaran; termografi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrasi output teknologi PDM (getaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — integrasi output teknologi PDM (getaran; termografi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Pada akhir subbab, pembaca sanggup membedakan integrasi output teknologi PDM (getaran dari termografi dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrasi output teknologi PDM (getaran, oli, termografi sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: run-to-failure sah untuk mode tanpa konsekuensi serius. Pembaca dikenalkan pada kosakata pokoknya — integrasi output teknologi PDM (getaran; termografi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrasi output teknologi PDM (getaran, oli, termografi diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrasi output teknologi PDM (getaran, oli, termografi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrasi output teknologi PDM (getaran dari awal sampai akhir: rumusan soal, penerapan pakem perawatan intrusif berlebih justru dapat memicu cacat baru pada integrasi output teknologi PDM (getaran, oli, termografi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrasi output teknologi PDM (getaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrasi output teknologi PDM (getaran, oli, termografi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrasi output teknologi PDM (getaran, oli, termografi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada integrasi output teknologi PDM (getaran, oli, termografi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RCM mulai dari fungsi, bukan dari komponen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrasi output teknologi PDM (getaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrasi output teknologi PDM (getaran, oli, termografi, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Pembaca dikenalkan pada kosakata pokoknya — integrasi output teknologi PDM (getaran; termografi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrasi output teknologi PDM (getaran, oli, termografi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrasi output teknologi PDM (getaran, oli, termografi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi yang memuat integrasi output teknologi PDM (getaran: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada integrasi output teknologi PDM (getaran, oli, termografi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrasi output teknologi PDM (getaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrasi output teknologi PDM (getaran, oli, termografi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami integrasi output teknologi PDM (getaran, oli, termografi untuk dipakai pada bab berikutnya, "Teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini; Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata; Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi; Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai integrasi output teknologi PDM (getaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian integrasi output teknologi PDM (getaran dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — integrasi output teknologi PDM (getaran; termografi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, integrasi output teknologi PDM (getaran, oli, termografi meletakkan bekal bagi seluruh rangkaian teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Ke depan, hasilnya diteruskan ke "Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai integrasi output teknologi PDM (getaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan integrasi output teknologi PDM (getaran dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada kasus nyata pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (integrasi output teknologi PDM (getaran; termografi) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada integrasi output teknologi PDM (getaran, oli, termografi, kekeliruan khas pembaca adalah tertukar antara integrasi output teknologi PDM (getaran dan termografi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrasi output teknologi PDM (getaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrasi output teknologi PDM (getaran, oli, termografi, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (integrasi output teknologi PDM (getaran; termografi) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrasi output teknologi PDM (getaran, oli, termografi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrasi output teknologi PDM (getaran, oli, termografi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi yang memuat integrasi output teknologi PDM (getaran: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada integrasi output teknologi PDM (getaran, oli, termografi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrasi output teknologi PDM (getaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrasi output teknologi PDM (getaran, oli, termografi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada integrasi output teknologi PDM (getaran, oli, termografi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (run-to-failure sah untuk mode tanpa konsekuensi serius); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai integrasi output teknologi PDM (getaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — integrasi output teknologi PDM (getaran; termografi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Sintesis sementara mengenai integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrasi output teknologi PDM (getaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai integrasi output teknologi PDM (getaran dalam teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrasi output teknologi PDM (getaran, oli, termografi, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — integrasi output teknologi PDM (getaran; termografi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrasi output teknologi PDM (getaran, oli, termografi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrasi output teknologi PDM (getaran, oli, termografi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi yang memuat integrasi output teknologi PDM (getaran: diketahui dan ditanyakan ditulis lebih dulu, pakem RCM mulai dari fungsi, bukan dari komponen diterapkan pada integrasi output teknologi PDM (getaran, oli, termografi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrasi output teknologi PDM (getaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrasi output teknologi PDM (getaran, oli, termografi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait integrasi output teknologi PDM (getaran, oli, termografi untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar kapan on-condition versus scheduled; Mekanisme kapan on-condition versus scheduled langkah demi langkah; Penerapan kapan on-condition versus scheduled pada kasus nyata; Batas keabsahan dan kegagalan model kapan on-condition versus scheduled. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan on-condition versus scheduled — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Pokok hubungan dasar kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan on-condition versus scheduled dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — kapan on-condition versus scheduled — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan on-condition versus scheduled bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan on-condition versus scheduled dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled diambil kasus yang memuat kapan on-condition versus scheduled, lalu kapan on-condition versus scheduled dikerjakan mengikuti pakem tujuh pertanyaan Moubray menuntun analisis RCM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan on-condition versus scheduled dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan on-condition versus scheduled harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab berikutnya ("Mekanisme kapan on-condition versus scheduled langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kapan on-condition versus scheduled meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ke depan, hasilnya diteruskan ke "Mekanisme kapan on-condition versus scheduled langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kapan on-condition versus scheduled, kekeliruan khas pembaca adalah tertukar antara kapan on-condition versus scheduled dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme kapan on-condition versus scheduled langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan on-condition versus scheduled — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kapan on-condition versus scheduled langkah demi langkah dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan on-condition versus scheduled sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan on-condition versus scheduled diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan on-condition versus scheduled pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan on-condition versus scheduled dari awal sampai akhir: rumusan soal, penerapan pakem run-to-failure sah untuk mode tanpa konsekuensi serius pada kapan on-condition versus scheduled, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan on-condition versus scheduled yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan on-condition versus scheduled dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kapan on-condition versus scheduled") dan subbab berikutnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kapan on-condition versus scheduled pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan on-condition versus scheduled sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kapan on-condition versus scheduled rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RCM mulai dari fungsi, bukan dari komponen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kapan on-condition versus scheduled pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan on-condition versus scheduled pada kasus nyata dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan on-condition versus scheduled sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan on-condition versus scheduled diringkas oleh pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan on-condition versus scheduled pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan on-condition versus scheduled dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada kapan on-condition versus scheduled, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan on-condition versus scheduled yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan on-condition versus scheduled dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kapan on-condition versus scheduled langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kapan on-condition versus scheduled langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan on-condition versus scheduled sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kapan on-condition versus scheduled rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tujuh pertanyaan Moubray menuntun analisis RCM, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan on-condition versus scheduled tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Pokok kegagalan model kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — kapan on-condition versus scheduled — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kapan on-condition versus scheduled pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kapan on-condition versus scheduled dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan on-condition versus scheduled dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — kapan on-condition versus scheduled — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan on-condition versus scheduled bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan on-condition versus scheduled dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled diambil kasus yang memuat kapan on-condition versus scheduled, lalu kapan on-condition versus scheduled dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan on-condition versus scheduled dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan on-condition versus scheduled harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled dengan pakem tujuh pertanyaan Moubray menuntun analisis RCM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kapan on-condition versus scheduled, kekeliruan khas pembaca adalah tertukar antara kapan on-condition versus scheduled dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled") dan subbab berikutnya ("Sintesis sementara mengenai kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tujuh pertanyaan Moubray menuntun analisis RCM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan on-condition versus scheduled tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kapan on-condition versus scheduled dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada kapan on-condition versus scheduled untuk dipakai pada bab berikutnya, "Pendalaman: follow-through dan verifikasi". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Pendalaman: follow-through dan verifikasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme follow-through dan verifikasi langkah demi langkah; Batas keabsahan dan kegagalan model follow-through dan verifikasi; Pertanyaan terbuka terkait follow-through dan verifikasi; Sejarah singkat pemahaman tentang follow-through dan verifikasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: follow-through dan verifikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme follow-through dan verifikasi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pendalaman: follow-through dan verifikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai follow-through — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme follow-through dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok verifikasi langkah demi langkah pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti follow-through dan verifikasi sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — follow-through; verifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: follow-through dan verifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur follow-through dan verifikasi diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi follow-through dan verifikasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus follow-through dari awal sampai akhir: rumusan soal, penerapan pakem run-to-failure sah untuk mode tanpa konsekuensi serius pada follow-through dan verifikasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data follow-through yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang follow-through dan verifikasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: follow-through dan verifikasi. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, follow-through dan verifikasi meletakkan bekal bagi seluruh rangkaian pendalaman: follow-through dan verifikasi. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model follow-through dan verifikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil follow-through dan verifikasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada follow-through dan verifikasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: follow-through dan verifikasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem RCM mulai dari fungsi, bukan dari komponen, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pendalaman: follow-through dan verifikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil follow-through dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok kegagalan model follow-through pada subbab ini</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti follow-through dan verifikasi sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — follow-through; verifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: follow-through dan verifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur follow-through dan verifikasi diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi follow-through dan verifikasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus follow-through dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada follow-through dan verifikasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data follow-through yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang follow-through dan verifikasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: follow-through dan verifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme follow-through dan verifikasi langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme follow-through dan verifikasi langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, follow-through dan verifikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait follow-through dan verifikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil follow-through dan verifikasi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pendalaman: follow-through dan verifikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai follow-through — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait follow-through dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah follow-through dan verifikasi, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — follow-through; verifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: follow-through dan verifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks follow-through dan verifikasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada follow-through dan verifikasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: follow-through dan verifikasi yang memuat follow-through: diketahui dan ditanyakan ditulis lebih dulu, pakem run-to-failure sah untuk mode tanpa konsekuensi serius diterapkan pada follow-through dan verifikasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada follow-through diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada follow-through dan verifikasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: follow-through dan verifikasi. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model follow-through dan verifikasi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model follow-through dan verifikasi" sebagai bekal masuk; tanpa bekal itu, follow-through dan verifikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang follow-through dan verifikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pendalaman: follow-through dan verifikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai follow-through — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang follow-through dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah follow-through dan verifikasi, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: run-to-failure sah untuk mode tanpa konsekuensi serius. Unsur istilah yang menyusunnya (follow-through; verifikasi) diurai lebih dulu, sebab kekeliruan pada pendalaman: follow-through dan verifikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks follow-through dan verifikasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada follow-through dan verifikasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: follow-through dan verifikasi yang memuat follow-through: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada follow-through dan verifikasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada follow-through diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada follow-through dan verifikasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: follow-through dan verifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait follow-through dan verifikasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait follow-through dan verifikasi" sebagai bekal masuk; tanpa bekal itu, follow-through dan verifikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pendalaman: follow-through dan verifikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil follow-through dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam follow-through dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah follow-through dan verifikasi, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: run-to-failure sah untuk mode tanpa konsekuensi serius. Istilah penyusunnya — follow-through; verifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: follow-through dan verifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks follow-through dan verifikasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada follow-through dan verifikasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: follow-through dan verifikasi yang memuat follow-through: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada follow-through dan verifikasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada follow-through diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada follow-through dan verifikasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: follow-through dan verifikasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang follow-through dan verifikasi") dan subbab berikutnya ("Sintesis sementara mengenai follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang follow-through dan verifikasi" sebagai bekal masuk; tanpa bekal itu, follow-through dan verifikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai follow-through dan verifikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pendalaman: follow-through dan verifikasi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai follow-through — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai follow-through dalam pendalaman: follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: follow-through dan verifikasi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — follow-through; verifikasi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: follow-through dan verifikasi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada follow-through dan verifikasi bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal follow-through dan verifikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: follow-through dan verifikasi diambil kasus yang memuat follow-through, lalu follow-through dan verifikasi dikerjakan mengikuti pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data follow-through dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga follow-through dan verifikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: follow-through dan verifikasi. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi" sebagai bekal masuk; tanpa bekal itu, follow-through dan verifikasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: follow-through dan verifikasi untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pendalaman: follow-through dan verifikasi dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini; Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah; Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata; Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrasi output teknologi PDM (getaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (integrasi output teknologi PDM (getaran; termografi) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab berikutnya ("Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, integrasi output teknologi PDM (getaran, oli, termografi meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ke depan, hasilnya diteruskan ke "Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Pada akhir subbab, pembaca sanggup membedakan integrasi output teknologi PDM (getaran dari termografi dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrasi output teknologi PDM (getaran, oli, termografi, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — integrasi output teknologi PDM (getaran; termografi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrasi output teknologi PDM (getaran, oli, termografi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrasi output teknologi PDM (getaran, oli, termografi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi yang memuat integrasi output teknologi PDM (getaran: diketahui dan ditanyakan ditulis lebih dulu, pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding diterapkan pada integrasi output teknologi PDM (getaran, oli, termografi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrasi output teknologi PDM (getaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrasi output teknologi PDM (getaran, oli, termografi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian integrasi output teknologi PDM (getaran, oli, termografi dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem RCM mulai dari fungsi, bukan dari komponen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada integrasi output teknologi PDM (getaran, oli, termografi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kurva P-F memberi jendela deteksi sebelum gagal fungsional); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrasi output teknologi PDM (getaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — run-to-failure sah untuk mode tanpa konsekuensi serius. Pembaca dikenalkan pada kosakata pokoknya — integrasi output teknologi PDM (getaran; termografi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme integrasi output teknologi PDM (getaran, oli, termografi langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada integrasi output teknologi PDM (getaran, oli, termografi, kekeliruan khas pembaca adalah tertukar antara integrasi output teknologi PDM (getaran dan termografi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Pada akhir subbab, pembaca sanggup membedakan integrasi output teknologi PDM (getaran dari termografi dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrasi output teknologi PDM (getaran, oli, termografi sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Pembaca dikenalkan pada kosakata pokoknya — integrasi output teknologi PDM (getaran; termografi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrasi output teknologi PDM (getaran, oli, termografi diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrasi output teknologi PDM (getaran, oli, termografi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrasi output teknologi PDM (getaran dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada integrasi output teknologi PDM (getaran, oli, termografi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrasi output teknologi PDM (getaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrasi output teknologi PDM (getaran, oli, termografi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan integrasi output teknologi PDM (getaran, oli, termografi pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrasi output teknologi PDM (getaran, oli, termografi sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok integrasi output teknologi PDM (getaran tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti integrasi output teknologi PDM (getaran, oli, termografi sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — integrasi output teknologi PDM (getaran; termografi — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur integrasi output teknologi PDM (getaran, oli, termografi diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi integrasi output teknologi PDM (getaran, oli, termografi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus integrasi output teknologi PDM (getaran dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada integrasi output teknologi PDM (getaran, oli, termografi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data integrasi output teknologi PDM (getaran yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang integrasi output teknologi PDM (getaran, oli, termografi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil integrasi output teknologi PDM (getaran, oli, termografi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada integrasi output teknologi PDM (getaran, oli, termografi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem perawatan intrusif berlebih justru dapat memicu cacat baru, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrasi output teknologi PDM (getaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah integrasi output teknologi PDM (getaran, oli, termografi, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — integrasi output teknologi PDM (getaran; termografi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks integrasi output teknologi PDM (getaran, oli, termografi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada integrasi output teknologi PDM (getaran, oli, termografi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi yang memuat integrasi output teknologi PDM (getaran: diketahui dan ditanyakan ditulis lebih dulu, pakem RCM mulai dari fungsi, bukan dari komponen diterapkan pada integrasi output teknologi PDM (getaran, oli, termografi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada integrasi output teknologi PDM (getaran diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada integrasi output teknologi PDM (getaran, oli, termografi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Sintesis sementara mengenai integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Pada akhir subbab, pembaca sanggup membedakan integrasi output teknologi PDM (getaran dari termografi dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai integrasi output teknologi PDM (getaran dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (integrasi output teknologi PDM (getaran; termografi) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada integrasi output teknologi PDM (getaran, oli, termografi dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah; Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →; Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →; Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil condition-based maintenance (CBM): arsitektur (deteksi → data → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah condition-based maintenance (CBM): arsitektur (deteksi → data →, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (condition-based maintenance (CBM): arsitektur (deteksi → data →) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →: diketahui dan ditanyakan ditulis lebih dulu, pakem perawatan intrusif berlebih justru dapat memicu cacat baru diterapkan pada condition-based maintenance (CBM): arsitektur (deteksi → data → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada condition-based maintenance (CBM): arsitektur (deteksi → data → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab berikutnya ("Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, condition-based maintenance (CBM): arsitektur (deteksi → data → meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tujuh pertanyaan Moubray menuntun analisis RCM dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada condition-based maintenance (CBM): arsitektur (deteksi → data → ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RCM mulai dari fungsi, bukan dari komponen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok condition-based maintenance (CBM): arsitektur (deteksi → data → tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data → dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (condition-based maintenance (CBM): arsitektur (deteksi → data →) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok condition-based maintenance (CBM): arsitektur (deteksi → data → tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — condition-based maintenance (CBM): arsitektur (deteksi → data → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: perawatan intrusif berlebih justru dapat memicu cacat baru. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem tujuh pertanyaan Moubray menuntun analisis RCM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data → dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — condition-based maintenance (CBM): arsitektur (deteksi → data → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem perawatan intrusif berlebih justru dapat memicu cacat baru pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada condition-based maintenance (CBM): arsitektur (deteksi → data → rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data → dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah condition-based maintenance (CBM): arsitektur (deteksi → data →, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada condition-based maintenance (CBM): arsitektur (deteksi → data → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada condition-based maintenance (CBM): arsitektur (deteksi → data → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok condition-based maintenance (CBM): arsitektur (deteksi → data → tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah condition-based maintenance (CBM): arsitektur (deteksi → data →, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →: diketahui dan ditanyakan ditulis lebih dulu, pakem run-to-failure sah untuk mode tanpa konsekuensi serius diterapkan pada condition-based maintenance (CBM): arsitektur (deteksi → data → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada condition-based maintenance (CBM): arsitektur (deteksi → data → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang condition-based maintenance (CBM): arsitektur (deteksi → data → untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian penentuan trigger level dan alarm dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar penentuan trigger level dan alarm; Mekanisme penentuan trigger level dan alarm langkah demi langkah; Batas keabsahan dan kegagalan model penentuan trigger level dan alarm. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian penentuan trigger level dan alarm dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penentuan trigger level dan alarm secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok penentuan trigger level tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian penentuan trigger level dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok alarm pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penentuan trigger level dan alarm dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — penentuan trigger level; alarm — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penentuan trigger level dan alarm bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penentuan trigger level dan alarm dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm diambil kasus yang memuat penentuan trigger level, lalu penentuan trigger level dan alarm dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penentuan trigger level dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penentuan trigger level dan alarm harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar penentuan trigger level dan alarm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, penentuan trigger level dan alarm meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar penentuan trigger level dan alarm", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar penentuan trigger level dan alarm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penentuan trigger level dan alarm secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil penentuan trigger level dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok hubungan dasar penentuan trigger level pada subbab ini</li>
    <li>Pokok alarm pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penentuan trigger level dan alarm sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — penentuan trigger level; alarm — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penentuan trigger level dan alarm diringkas oleh pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penentuan trigger level dan alarm pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penentuan trigger level dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada penentuan trigger level dan alarm, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penentuan trigger level yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penentuan trigger level dan alarm dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ruang subbab sebelumnya ("Pengertian penentuan trigger level dan alarm dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme penentuan trigger level dan alarm langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian penentuan trigger level dan alarm dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, penentuan trigger level dan alarm kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme penentuan trigger level dan alarm langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penentuan trigger level dan alarm sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada penentuan trigger level dan alarm rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tujuh pertanyaan Moubray menuntun analisis RCM, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme penentuan trigger level dan alarm langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penentuan trigger level dan alarm secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penentuan trigger level — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme penentuan trigger level dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok alarm langkah demi langkah pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penentuan trigger level dan alarm dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — penentuan trigger level; alarm — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penentuan trigger level dan alarm bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penentuan trigger level dan alarm dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm diambil kasus yang memuat penentuan trigger level, lalu penentuan trigger level dan alarm dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penentuan trigger level dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penentuan trigger level dan alarm harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar penentuan trigger level dan alarm") dan subbab berikutnya ("Batas keabsahan dan kegagalan model penentuan trigger level dan alarm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar penentuan trigger level dan alarm" sebagai bekal masuk; tanpa bekal itu, penentuan trigger level dan alarm kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model penentuan trigger level dan alarm", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada penentuan trigger level dan alarm, kekeliruan khas pembaca adalah tertukar antara penentuan trigger level dan alarm, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model penentuan trigger level dan alarm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penentuan trigger level dan alarm secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penentuan trigger level — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok kegagalan model penentuan trigger level pada subbab ini</li>
    <li>Pokok alarm pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penentuan trigger level dan alarm sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — penentuan trigger level; alarm — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penentuan trigger level dan alarm diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penentuan trigger level dan alarm pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penentuan trigger level dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada penentuan trigger level dan alarm, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penentuan trigger level yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penentuan trigger level dan alarm dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ruang subbab sebelumnya ("Mekanisme penentuan trigger level dan alarm langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait penentuan trigger level dan alarm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme penentuan trigger level dan alarm langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, penentuan trigger level dan alarm kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait penentuan trigger level dan alarm", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penentuan trigger level dan alarm sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait penentuan trigger level dan alarm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penentuan trigger level dan alarm secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penentuan trigger level — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait penentuan trigger level dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok alarm pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti penentuan trigger level dan alarm sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: RCM mulai dari fungsi, bukan dari komponen. Istilah penyusunnya — penentuan trigger level; alarm — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur penentuan trigger level dan alarm diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi penentuan trigger level dan alarm pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus penentuan trigger level dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada penentuan trigger level dan alarm, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data penentuan trigger level yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang penentuan trigger level dan alarm dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model penentuan trigger level dan alarm") dan subbab berikutnya ("Sintesis sementara mengenai penentuan trigger level dan alarm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model penentuan trigger level dan alarm" sebagai bekal masuk; tanpa bekal itu, penentuan trigger level dan alarm kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai penentuan trigger level dan alarm", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil penentuan trigger level dan alarm sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai penentuan trigger level dan alarm</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan penentuan trigger level dan alarm secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai penentuan trigger level — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai penentuan trigger level dalam sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm</li>
    <li>Pokok alarm pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: penentuan trigger level dan alarm dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (penentuan trigger level; alarm) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada penentuan trigger level dan alarm bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal penentuan trigger level dan alarm dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm diambil kasus yang memuat penentuan trigger level, lalu penentuan trigger level dan alarm dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data penentuan trigger level dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga penentuan trigger level dan alarm harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait penentuan trigger level dan alarm") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait penentuan trigger level dan alarm" sebagai bekal masuk; tanpa bekal itu, penentuan trigger level dan alarm kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm untuk dipakai pada bab berikutnya, "Bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang penentuan trigger level dan alarm dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata; Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →; Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →; Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (condition-based maintenance (CBM): arsitektur (deteksi → data →) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem run-to-failure sah untuk mode tanpa konsekuensi serius pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, condition-based maintenance (CBM): arsitektur (deteksi → data → meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem RCM mulai dari fungsi, bukan dari komponen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada condition-based maintenance (CBM): arsitektur (deteksi → data → rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil condition-based maintenance (CBM): arsitektur (deteksi → data → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Pada akhir subbab, pembaca sanggup membedakan condition-based maintenance (CBM): arsitektur (deteksi → data → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem tujuh pertanyaan Moubray menuntun analisis RCM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada condition-based maintenance (CBM): arsitektur (deteksi → data →, kekeliruan khas pembaca adalah tertukar antara condition-based maintenance (CBM): arsitektur (deteksi → data → dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok condition-based maintenance (CBM): arsitektur (deteksi → data → tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem tujuh pertanyaan Moubray menuntun analisis RCM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data → dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: perawatan intrusif berlebih justru dapat memicu cacat baru. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → untuk dipakai pada bab berikutnya, "Model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem tujuh pertanyaan Moubray menuntun analisis RCM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi; Bukti, data, dan contoh pendukung integrasi output teknologi PDM (getaran, oli, termografi; Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi; Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrasi output teknologi PDM (getaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok hubungan dasar integrasi output teknologi PDM (getaran pada subbab ini</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (integrasi output teknologi PDM (getaran; termografi) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, integrasi output teknologi PDM (getaran, oli, termografi meletakkan bekal bagi seluruh rangkaian model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada integrasi output teknologi PDM (getaran, oli, termografi, kekeliruan khas pembaca adalah tertukar antara integrasi output teknologi PDM (getaran dan termografi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrasi output teknologi PDM (getaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung integrasi output teknologi PDM (getaran pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — integrasi output teknologi PDM (getaran; termografi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil integrasi output teknologi PDM (getaran dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Istilah penyusunnya — integrasi output teknologi PDM (getaran; termografi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada integrasi output teknologi PDM (getaran, oli, termografi, kekeliruan khas pembaca adalah tertukar antara integrasi output teknologi PDM (getaran dan termografi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Pada akhir subbab, pembaca sanggup membedakan integrasi output teknologi PDM (getaran dari termografi dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait integrasi output teknologi PDM (getaran dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Istilah penyusunnya — integrasi output teknologi PDM (getaran; termografi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi dengan pakem tujuh pertanyaan Moubray menuntun analisis RCM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Pada akhir subbab, pembaca sanggup membedakan integrasi output teknologi PDM (getaran dari termografi dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Unsur istilah yang menyusunnya (integrasi output teknologi PDM (getaran; termografi) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran, oli, termografi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan integrasi output teknologi PDM (getaran, oli, termografi secara tepat dalam rangkaian model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai integrasi output teknologi PDM (getaran — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam integrasi output teknologi PDM (getaran dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi</li>
    <li>Pokok termografi pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: integrasi output teknologi PDM (getaran, oli, termografi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (integrasi output teknologi PDM (getaran; termografi) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada integrasi output teknologi PDM (getaran, oli, termografi bertumpu pada pakem kelompok ini: RCM mulai dari fungsi, bukan dari komponen. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal integrasi output teknologi PDM (getaran, oli, termografi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi diambil kasus yang memuat integrasi output teknologi PDM (getaran, lalu integrasi output teknologi PDM (getaran, oli, termografi dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data integrasi output teknologi PDM (getaran dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga integrasi output teknologi PDM (getaran, oli, termografi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang integrasi output teknologi PDM (getaran, oli, termografi" sebagai bekal masuk; tanpa bekal itu, integrasi output teknologi PDM (getaran, oli, termografi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan model teoretis untuk integrasi output teknologi PDM (getaran, oli, termografi dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini; Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah; Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →; Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem perawatan intrusif berlebih justru dapat memicu cacat baru sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab berikutnya ("Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, condition-based maintenance (CBM): arsitektur (deteksi → data → meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Ke depan, hasilnya diteruskan ke "Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — condition-based maintenance (CBM): arsitektur (deteksi → data → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem tujuh pertanyaan Moubray menuntun analisis RCM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada condition-based maintenance (CBM): arsitektur (deteksi → data →, kekeliruan khas pembaca adalah tertukar antara condition-based maintenance (CBM): arsitektur (deteksi → data → dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Pada akhir subbab, pembaca sanggup membedakan condition-based maintenance (CBM): arsitektur (deteksi → data → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah") dan subbab berikutnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem RCM mulai dari fungsi, bukan dari komponen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil condition-based maintenance (CBM): arsitektur (deteksi → data → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah condition-based maintenance (CBM): arsitektur (deteksi → data →, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — condition-based maintenance (CBM): arsitektur (deteksi → data → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →: diketahui dan ditanyakan ditulis lebih dulu, pakem tujuh pertanyaan Moubray menuntun analisis RCM diterapkan pada condition-based maintenance (CBM): arsitektur (deteksi → data → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada condition-based maintenance (CBM): arsitektur (deteksi → data → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada condition-based maintenance (CBM): arsitektur (deteksi → data → ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (perawatan intrusif berlebih justru dapat memicu cacat baru); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok condition-based maintenance (CBM): arsitektur (deteksi → data → tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — condition-based maintenance (CBM): arsitektur (deteksi → data → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem tujuh pertanyaan Moubray menuntun analisis RCM; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil condition-based maintenance (CBM): arsitektur (deteksi → data → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data → dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — condition-based maintenance (CBM): arsitektur (deteksi → data → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada condition-based maintenance (CBM): arsitektur (deteksi → data → rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem run-to-failure sah untuk mode tanpa konsekuensi serius, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok condition-based maintenance (CBM): arsitektur (deteksi → data → tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dalam parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (condition-based maintenance (CBM): arsitektur (deteksi → data →) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada condition-based maintenance (CBM): arsitektur (deteksi → data → untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →; Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata; Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil condition-based maintenance (CBM): arsitektur (deteksi → data → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, condition-based maintenance (CBM): arsitektur (deteksi → data → meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil condition-based maintenance (CBM): arsitektur (deteksi → data → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (condition-based maintenance (CBM): arsitektur (deteksi → data →) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem tujuh pertanyaan Moubray menuntun analisis RCM pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Pada akhir subbab, pembaca sanggup membedakan condition-based maintenance (CBM): arsitektur (deteksi → data → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — condition-based maintenance (CBM): arsitektur (deteksi → data → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada condition-based maintenance (CBM): arsitektur (deteksi → data →, kekeliruan khas pembaca adalah tertukar antara condition-based maintenance (CBM): arsitektur (deteksi → data → dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah condition-based maintenance (CBM): arsitektur (deteksi → data →, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada condition-based maintenance (CBM): arsitektur (deteksi → data → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada condition-based maintenance (CBM): arsitektur (deteksi → data → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada condition-based maintenance (CBM): arsitektur (deteksi → data → ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (perawatan intrusif berlebih justru dapat memicu cacat baru); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok condition-based maintenance (CBM): arsitektur (deteksi → data → tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah condition-based maintenance (CBM): arsitektur (deteksi → data →, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →: diketahui dan ditanyakan ditulis lebih dulu, pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus diterapkan pada condition-based maintenance (CBM): arsitektur (deteksi → data → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada condition-based maintenance (CBM): arsitektur (deteksi → data → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan condition-based maintenance (CBM): arsitektur (deteksi → data → untuk dipakai pada bab berikutnya, "Teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →; Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata; Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Pada akhir subbab, pembaca sanggup membedakan condition-based maintenance (CBM): arsitektur (deteksi → data → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Pembaca dikenalkan pada kosakata pokoknya — condition-based maintenance (CBM): arsitektur (deteksi → data → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, condition-based maintenance (CBM): arsitektur (deteksi → data → meletakkan bekal bagi seluruh rangkaian teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (condition-based maintenance (CBM): arsitektur (deteksi → data →) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem perawatan intrusif berlebih justru dapat memicu cacat baru sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian condition-based maintenance (CBM): arsitektur (deteksi → data → dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai condition-based maintenance (CBM): arsitektur (deteksi → data → — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem perawatan intrusif berlebih justru dapat memicu cacat baru pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem RCM mulai dari fungsi, bukan dari komponen; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada condition-based maintenance (CBM): arsitektur (deteksi → data → rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Pada akhir subbab, pembaca sanggup membedakan condition-based maintenance (CBM): arsitektur (deteksi → data → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: run-to-failure sah untuk mode tanpa konsekuensi serius; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah condition-based maintenance (CBM): arsitektur (deteksi → data →, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (condition-based maintenance (CBM): arsitektur (deteksi → data →) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →: diketahui dan ditanyakan ditulis lebih dulu, pakem run-to-failure sah untuk mode tanpa konsekuensi serius diterapkan pada condition-based maintenance (CBM): arsitektur (deteksi → data → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada condition-based maintenance (CBM): arsitektur (deteksi → data → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan condition-based maintenance (CBM): arsitektur (deteksi → data → pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem perawatan intrusif berlebih justru dapat memicu cacat baru dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil condition-based maintenance (CBM): arsitektur (deteksi → data → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data → dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data → untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada condition-based maintenance (CBM): arsitektur (deteksi → data → rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait condition-based maintenance (CBM): arsitektur (deteksi → data →. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tujuh pertanyaan Moubray menuntun analisis RCM, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar condition-based maintenance (CBM): arsitektur (deteksi → data →; Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah; Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →; Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Pada akhir subbab, pembaca sanggup membedakan condition-based maintenance (CBM): arsitektur (deteksi → data → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Pokok hubungan dasar condition-based maintenance (CBM): arsitektur (deteksi → data → pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — condition-based maintenance (CBM): arsitektur (deteksi → data → — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab berikutnya ("Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, condition-based maintenance (CBM): arsitektur (deteksi → data → meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Ke depan, hasilnya diteruskan ke "Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada condition-based maintenance (CBM): arsitektur (deteksi → data →, kekeliruan khas pembaca adalah tertukar antara condition-based maintenance (CBM): arsitektur (deteksi → data → dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil condition-based maintenance (CBM): arsitektur (deteksi → data → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: condition-based maintenance (CBM): arsitektur (deteksi → data → dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (condition-based maintenance (CBM): arsitektur (deteksi → data →) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada condition-based maintenance (CBM): arsitektur (deteksi → data → bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal condition-based maintenance (CBM): arsitektur (deteksi → data → dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → diambil kasus yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu condition-based maintenance (CBM): arsitektur (deteksi → data → dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data condition-based maintenance (CBM): arsitektur (deteksi → data → dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga condition-based maintenance (CBM): arsitektur (deteksi → data → harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada condition-based maintenance (CBM): arsitektur (deteksi → data →, kekeliruan khas pembaca adalah tertukar antara condition-based maintenance (CBM): arsitektur (deteksi → data → dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Pada akhir subbab, pembaca sanggup membedakan condition-based maintenance (CBM): arsitektur (deteksi → data → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data → dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah condition-based maintenance (CBM): arsitektur (deteksi → data →, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Pembaca dikenalkan pada kosakata pokoknya — condition-based maintenance (CBM): arsitektur (deteksi → data → — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → yang memuat condition-based maintenance (CBM): arsitektur (deteksi → data →: diketahui dan ditanyakan ditulis lebih dulu, pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding diterapkan pada condition-based maintenance (CBM): arsitektur (deteksi → data → baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada condition-based maintenance (CBM): arsitektur (deteksi → data → diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada condition-based maintenance (CBM): arsitektur (deteksi → data →, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme condition-based maintenance (CBM): arsitektur (deteksi → data → langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil condition-based maintenance (CBM): arsitektur (deteksi → data → dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data → dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Unsur istilah yang menyusunnya (condition-based maintenance (CBM): arsitektur (deteksi → data →) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada condition-based maintenance (CBM): arsitektur (deteksi → data → rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tujuh pertanyaan Moubray menuntun analisis RCM, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data →</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan condition-based maintenance (CBM): arsitektur (deteksi → data → secara tepat dalam rangkaian pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Pada akhir subbab, pembaca sanggup membedakan condition-based maintenance (CBM): arsitektur (deteksi → data → dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam condition-based maintenance (CBM): arsitektur (deteksi → data → dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti condition-based maintenance (CBM): arsitektur (deteksi → data → sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (condition-based maintenance (CBM): arsitektur (deteksi → data →) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur condition-based maintenance (CBM): arsitektur (deteksi → data → diringkas oleh pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi condition-based maintenance (CBM): arsitektur (deteksi → data → pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus condition-based maintenance (CBM): arsitektur (deteksi → data → dari awal sampai akhir: rumusan soal, penerapan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus pada condition-based maintenance (CBM): arsitektur (deteksi → data →, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data condition-based maintenance (CBM): arsitektur (deteksi → data → yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang condition-based maintenance (CBM): arsitektur (deteksi → data → dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data →. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan condition-based maintenance (CBM): arsitektur (deteksi → data →" sebagai bekal masuk; tanpa bekal itu, condition-based maintenance (CBM): arsitektur (deteksi → data → kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar condition-based maintenance (CBM): arsitektur (deteksi → data → untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar follow-through dan verifikasi". Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil condition-based maintenance (CBM): arsitektur (deteksi → data → sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Pertanyaan terbuka seputar follow-through dan verifikasi</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar follow-through dan verifikasi; Penerapan follow-through dan verifikasi pada kasus nyata; Salah tafsir yang lazim mengenai follow-through dan verifikasi; Pertanyaan terbuka terkait follow-through dan verifikasi. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar follow-through dan verifikasi sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pertanyaan terbuka seputar follow-through dan verifikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil follow-through dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok hubungan dasar follow-through pada subbab ini</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah follow-through dan verifikasi, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — follow-through; verifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks follow-through dan verifikasi.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada follow-through dan verifikasi, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar follow-through dan verifikasi yang memuat follow-through: diketahui dan ditanyakan ditulis lebih dulu, pakem run-to-failure sah untuk mode tanpa konsekuensi serius diterapkan pada follow-through dan verifikasi baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada follow-through diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada follow-through dan verifikasi, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Ruang subbab berikutnya ("Penerapan follow-through dan verifikasi pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, follow-through dan verifikasi meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar follow-through dan verifikasi. Ke depan, hasilnya diteruskan ke "Penerapan follow-through dan verifikasi pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem perawatan intrusif berlebih justru dapat memicu cacat baru dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada follow-through dan verifikasi ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kurva P-F memberi jendela deteksi sebelum gagal fungsional); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan follow-through dan verifikasi pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pertanyaan terbuka seputar follow-through dan verifikasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok follow-through tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan follow-through dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada kasus nyata pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: follow-through dan verifikasi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — follow-through; verifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada follow-through dan verifikasi bertumpu pada pakem kelompok ini: run-to-failure sah untuk mode tanpa konsekuensi serius. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal follow-through dan verifikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar follow-through dan verifikasi diambil kasus yang memuat follow-through, lalu follow-through dan verifikasi dikerjakan mengikuti pakem perawatan intrusif berlebih justru dapat memicu cacat baru sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data follow-through dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga follow-through dan verifikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar follow-through dan verifikasi") dan subbab berikutnya ("Salah tafsir yang lazim mengenai follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar follow-through dan verifikasi" sebagai bekal masuk; tanpa bekal itu, follow-through dan verifikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai follow-through dan verifikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar follow-through dan verifikasi dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada follow-through dan verifikasi, kekeliruan khas pembaca adalah tertukar antara follow-through dan verifikasi, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pertanyaan terbuka seputar follow-through dan verifikasi. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok follow-through tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai follow-through dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti follow-through dan verifikasi sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — follow-through; verifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur follow-through dan verifikasi diringkas oleh pakem kelompok berikut: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi follow-through dan verifikasi pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus follow-through dari awal sampai akhir: rumusan soal, penerapan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional pada follow-through dan verifikasi, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data follow-through yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang follow-through dan verifikasi dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Ruang subbab sebelumnya ("Penerapan follow-through dan verifikasi pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan follow-through dan verifikasi pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, follow-through dan verifikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait follow-through dan verifikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem run-to-failure sah untuk mode tanpa konsekuensi serius; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil follow-through dan verifikasi sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada follow-through dan verifikasi rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pertanyaan terbuka seputar follow-through dan verifikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil follow-through dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait follow-through dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: follow-through dan verifikasi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (follow-through; verifikasi) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar follow-through dan verifikasi umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada follow-through dan verifikasi bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal follow-through dan verifikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar follow-through dan verifikasi diambil kasus yang memuat follow-through, lalu follow-through dan verifikasi dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data follow-through dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga follow-through dan verifikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai follow-through dan verifikasi") dan subbab berikutnya ("Sejarah singkat pemahaman tentang follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai follow-through dan verifikasi" sebagai bekal masuk; tanpa bekal itu, follow-through dan verifikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang follow-through dan verifikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar follow-through dan verifikasi dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pertanyaan terbuka seputar follow-through dan verifikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil follow-through dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang follow-through dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: follow-through dan verifikasi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — follow-through; verifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada follow-through dan verifikasi bertumpu pada pakem kelompok ini: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal follow-through dan verifikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar follow-through dan verifikasi diambil kasus yang memuat follow-through, lalu follow-through dan verifikasi dikerjakan mengikuti pakem tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data follow-through dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga follow-through dan verifikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar follow-through dan verifikasi dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait follow-through dan verifikasi") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait follow-through dan verifikasi" sebagai bekal masuk; tanpa bekal itu, follow-through dan verifikasi kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar follow-through dan verifikasi dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam follow-through dan verifikasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan follow-through dan verifikasi secara tepat dalam rangkaian pertanyaan terbuka seputar follow-through dan verifikasi. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil follow-through dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam follow-through dalam pertanyaan terbuka seputar follow-through dan verifikasi</li>
    <li>Pokok verifikasi pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: follow-through dan verifikasi dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — follow-through; verifikasi — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada follow-through dan verifikasi bertumpu pada pakem kelompok ini: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal follow-through dan verifikasi dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar follow-through dan verifikasi diambil kasus yang memuat follow-through, lalu follow-through dan verifikasi dikerjakan mengikuti pakem perawatan intrusif berlebih justru dapat memicu cacat baru sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data follow-through dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga follow-through dan verifikasi harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar follow-through dan verifikasi. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang follow-through dan verifikasi") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang follow-through dan verifikasi" sebagai bekal masuk; tanpa bekal itu, follow-through dan verifikasi kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar follow-through dan verifikasi untuk dipakai pada bab berikutnya, "Kapan on-condition versus scheduled". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar follow-through dan verifikasi dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Kapan on-condition versus scheduled</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui besaran penentu dan hubungan dasar kapan on-condition versus scheduled; Bukti, data, dan contoh pendukung kapan on-condition versus scheduled; Penerapan kapan on-condition versus scheduled pada kasus nyata; Salah tafsir yang lazim mengenai kapan on-condition versus scheduled. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan kapan on-condition versus scheduled sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian kapan on-condition versus scheduled. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan on-condition versus scheduled — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam kapan on-condition versus scheduled</li>
    <li>Pokok hubungan dasar kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — kapan on-condition versus scheduled — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kapan on-condition versus scheduled, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem tujuh pertanyaan Moubray menuntun analisis RCM diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kapan on-condition versus scheduled meletakkan bekal bagi seluruh rangkaian kapan on-condition versus scheduled. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem perawatan intrusif berlebih justru dapat memicu cacat baru dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kapan on-condition versus scheduled ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (RCM mulai dari fungsi, bukan dari komponen); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam kapan on-condition versus scheduled</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan on-condition versus scheduled sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan on-condition versus scheduled diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan on-condition versus scheduled pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan on-condition versus scheduled dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada kapan on-condition versus scheduled, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan on-condition versus scheduled yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan on-condition versus scheduled dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar kapan on-condition versus scheduled") dan subbab berikutnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kapan on-condition versus scheduled pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan on-condition versus scheduled sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kapan on-condition versus scheduled pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan on-condition versus scheduled pada kasus nyata dalam kapan on-condition versus scheduled</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; dimensi hitung terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan on-condition versus scheduled dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan on-condition versus scheduled bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan on-condition versus scheduled dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kapan on-condition versus scheduled diambil kasus yang memuat kapan on-condition versus scheduled, lalu kapan on-condition versus scheduled dikerjakan mengikuti pakem RCM mulai dari fungsi, bukan dari komponen sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan on-condition versus scheduled dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan on-condition versus scheduled harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan kapan on-condition versus scheduled dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kapan on-condition versus scheduled, kekeliruan khas pembaca adalah tertukar antara kapan on-condition versus scheduled dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kapan on-condition versus scheduled dalam kapan on-condition versus scheduled</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan on-condition versus scheduled dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (kapan on-condition versus scheduled) diurai lebih dulu, sebab kekeliruan pada kapan on-condition versus scheduled umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan on-condition versus scheduled bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan on-condition versus scheduled dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi kapan on-condition versus scheduled diambil kasus yang memuat kapan on-condition versus scheduled, lalu kapan on-condition versus scheduled dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan on-condition versus scheduled dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan on-condition versus scheduled harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kapan on-condition versus scheduled pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan kapan on-condition versus scheduled dengan pakem perawatan intrusif berlebih justru dapat memicu cacat baru; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kapan on-condition versus scheduled, kekeliruan khas pembaca adalah tertukar antara kapan on-condition versus scheduled dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kapan on-condition versus scheduled dalam kapan on-condition versus scheduled</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: perawatan intrusif berlebih justru dapat memicu cacat baru</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (kapan on-condition versus scheduled) diurai lebih dulu, sebab kekeliruan pada kapan on-condition versus scheduled umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: RCM mulai dari fungsi, bukan dari komponen. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kapan on-condition versus scheduled") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem perawatan intrusif berlebih justru dapat memicu cacat baru dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian kapan on-condition versus scheduled. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kapan on-condition versus scheduled dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan on-condition versus scheduled dalam kapan on-condition versus scheduled</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — kapan on-condition versus scheduled — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di kapan on-condition versus scheduled, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem run-to-failure sah untuk mode tanpa konsekuensi serius diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait kapan on-condition versus scheduled") dan subbab berikutnya ("Sintesis sementara mengenai kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem RCM mulai dari fungsi, bukan dari komponen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai kapan on-condition versus scheduled dalam kapan on-condition versus scheduled</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal kapan on-condition versus scheduled untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme kapan on-condition versus scheduled langkah demi langkah; Bukti, data, dan contoh pendukung kapan on-condition versus scheduled; Penerapan kapan on-condition versus scheduled pada kasus nyata; Batas keabsahan dan kegagalan model kapan on-condition versus scheduled. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme kapan on-condition versus scheduled langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kapan on-condition versus scheduled langkah demi langkah dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (kapan on-condition versus scheduled) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem RCM mulai dari fungsi, bukan dari komponen diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kapan on-condition versus scheduled meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada kapan on-condition versus scheduled ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (perawatan intrusif berlebih justru dapat memicu cacat baru); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan on-condition versus scheduled tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan on-condition versus scheduled dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan on-condition versus scheduled bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan on-condition versus scheduled dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled diambil kasus yang memuat kapan on-condition versus scheduled, lalu kapan on-condition versus scheduled dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan on-condition versus scheduled dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan on-condition versus scheduled harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme kapan on-condition versus scheduled langkah demi langkah") dan subbab berikutnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kapan on-condition versus scheduled langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan kapan on-condition versus scheduled pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan kapan on-condition versus scheduled pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kapan on-condition versus scheduled dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan kapan on-condition versus scheduled pada kasus nyata dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan on-condition versus scheduled sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan on-condition versus scheduled diringkas oleh pakem kelompok berikut: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan on-condition versus scheduled pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan on-condition versus scheduled dari awal sampai akhir: rumusan soal, penerapan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional pada kapan on-condition versus scheduled, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan on-condition versus scheduled yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan on-condition versus scheduled dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung kapan on-condition versus scheduled") dan subbab berikutnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem perawatan intrusif berlebih justru dapat memicu cacat baru; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan on-condition versus scheduled sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kapan on-condition versus scheduled rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Pada akhir subbab, pembaca sanggup membedakan kapan on-condition versus scheduled dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Pokok kegagalan model kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (kapan on-condition versus scheduled) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem tujuh pertanyaan Moubray menuntun analisis RCM diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Penerapan kapan on-condition versus scheduled pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan kapan on-condition versus scheduled pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem run-to-failure sah untuk mode tanpa konsekuensi serius dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan on-condition versus scheduled — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai kapan on-condition versus scheduled dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: kurva P-F memberi jendela deteksi sebelum gagal fungsional; kerangka kerja terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan on-condition versus scheduled sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (kapan on-condition versus scheduled) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan on-condition versus scheduled diringkas oleh pakem kelompok berikut: tujuh pertanyaan Moubray menuntun analisis RCM. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan on-condition versus scheduled pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan on-condition versus scheduled dari awal sampai akhir: rumusan soal, penerapan pakem run-to-failure sah untuk mode tanpa konsekuensi serius pada kapan on-condition versus scheduled, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan on-condition versus scheduled yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan on-condition versus scheduled dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") dan subbab berikutnya ("Pertanyaan terbuka terkait kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan on-condition versus scheduled sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kapan on-condition versus scheduled rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem tujuh pertanyaan Moubray menuntun analisis RCM, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan on-condition versus scheduled tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait kapan on-condition versus scheduled dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah kapan on-condition versus scheduled, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks kapan on-condition versus scheduled.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada kapan on-condition versus scheduled, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled yang memuat kapan on-condition versus scheduled: diketahui dan ditanyakan ditulis lebih dulu, pakem tujuh pertanyaan Moubray menuntun analisis RCM diterapkan pada kapan on-condition versus scheduled baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada kapan on-condition versus scheduled diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada kapan on-condition versus scheduled, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang kapan on-condition versus scheduled untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang kapan on-condition versus scheduled". Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem RCM mulai dari fungsi, bukan dari komponen dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Batas keabsahan uraian tentang kapan on-condition versus scheduled</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui mekanisme kapan on-condition versus scheduled langkah demi langkah; Batas keabsahan dan kegagalan model kapan on-condition versus scheduled; Sejarah singkat pemahaman tentang kapan on-condition versus scheduled; Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang kapan on-condition versus scheduled sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme kapan on-condition versus scheduled langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian batas keabsahan uraian tentang kapan on-condition versus scheduled. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai kapan on-condition versus scheduled — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme kapan on-condition versus scheduled langkah demi langkah dalam batas keabsahan uraian tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; dimensi hitung terkait: kurva P-F memberi jendela deteksi sebelum gagal fungsional</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan on-condition versus scheduled sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Unsur istilah yang menyusunnya (kapan on-condition versus scheduled) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang kapan on-condition versus scheduled umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan on-condition versus scheduled diringkas oleh pakem kelompok berikut: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan on-condition versus scheduled pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan on-condition versus scheduled dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada kapan on-condition versus scheduled, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan on-condition versus scheduled yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan on-condition versus scheduled dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, kapan on-condition versus scheduled meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang kapan on-condition versus scheduled. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem tujuh pertanyaan Moubray menuntun analisis RCM; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan on-condition versus scheduled sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada kapan on-condition versus scheduled rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian batas keabsahan uraian tentang kapan on-condition versus scheduled. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil kapan on-condition versus scheduled dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang kapan on-condition versus scheduled</li>
    <li>Pokok kegagalan model kapan on-condition versus scheduled pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti kapan on-condition versus scheduled sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur kapan on-condition versus scheduled diringkas oleh pakem kelompok berikut: run-to-failure sah untuk mode tanpa konsekuensi serius. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi kapan on-condition versus scheduled pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus kapan on-condition versus scheduled dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada kapan on-condition versus scheduled, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data kapan on-condition versus scheduled yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang kapan on-condition versus scheduled dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Mekanisme kapan on-condition versus scheduled langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme kapan on-condition versus scheduled langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil kapan on-condition versus scheduled sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian batas keabsahan uraian tentang kapan on-condition versus scheduled. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan on-condition versus scheduled tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang kapan on-condition versus scheduled dalam batas keabsahan uraian tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: RCM mulai dari fungsi, bukan dari komponen</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan on-condition versus scheduled dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan on-condition versus scheduled bertumpu pada pakem kelompok ini: kurva P-F memberi jendela deteksi sebelum gagal fungsional. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan on-condition versus scheduled dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang kapan on-condition versus scheduled diambil kasus yang memuat kapan on-condition versus scheduled, lalu kapan on-condition versus scheduled dikerjakan mengikuti pakem tujuh pertanyaan Moubray menuntun analisis RCM sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan on-condition versus scheduled dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan on-condition versus scheduled harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model kapan on-condition versus scheduled") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang kapan on-condition versus scheduled dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian batas keabsahan uraian tentang kapan on-condition versus scheduled. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan on-condition versus scheduled tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan kapan on-condition versus scheduled dalam batas keabsahan uraian tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: tujuh pertanyaan Moubray menuntun analisis RCM; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan on-condition versus scheduled dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Pembaca dikenalkan pada kosakata pokoknya — kapan on-condition versus scheduled — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang kapan on-condition versus scheduled, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan on-condition versus scheduled bertumpu pada pakem kelompok ini: perawatan intrusif berlebih justru dapat memicu cacat baru. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan on-condition versus scheduled dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang kapan on-condition versus scheduled diambil kasus yang memuat kapan on-condition versus scheduled, lalu kapan on-condition versus scheduled dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan on-condition versus scheduled dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan on-condition versus scheduled harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang kapan on-condition versus scheduled dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang kapan on-condition versus scheduled") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang kapan on-condition versus scheduled dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada kapan on-condition versus scheduled, kekeliruan khas pembaca adalah tertukar antara kapan on-condition versus scheduled dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan kapan on-condition versus scheduled secara tepat dalam rangkaian batas keabsahan uraian tentang kapan on-condition versus scheduled. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok kapan on-condition versus scheduled tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam kapan on-condition versus scheduled dalam batas keabsahan uraian tentang kapan on-condition versus scheduled</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: kapan on-condition versus scheduled dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding. Istilah penyusunnya — kapan on-condition versus scheduled — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada kapan on-condition versus scheduled bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal kapan on-condition versus scheduled dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang kapan on-condition versus scheduled diambil kasus yang memuat kapan on-condition versus scheduled, lalu kapan on-condition versus scheduled dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data kapan on-condition versus scheduled dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga kapan on-condition versus scheduled harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang kapan on-condition versus scheduled. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan kapan on-condition versus scheduled" sebagai bekal masuk; tanpa bekal itu, kapan on-condition versus scheduled kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang kapan on-condition versus scheduled untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM". Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang kapan on-condition versus scheduled dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Perawatan Berbasis Kondisi: Menutup Loop dengan PDM" (Bidang Teknik Mesin, cabang Rekayasa Terapan dan Keandalan, kelompok Manajemen Perawatan dan RCM). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: run-to-failure sah untuk mode tanpa konsekuensi serius</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: perawatan intrusif berlebih justru dapat memicu cacat baru. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem run-to-failure sah untuk mode tanpa konsekuensi serius sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM dengan pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM dengan pakem RCM mulai dari fungsi, bukan dari komponen; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: RCM mulai dari fungsi, bukan dari komponen; dimensi hitung terkait: tujuh pertanyaan Moubray menuntun analisis RCM</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM dengan pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; dimensi hitung terkait: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem RCM mulai dari fungsi, bukan dari komponen diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Rekayasa Terapan dan Keandalan, pokok ini bertumpu pada pakem kurva P-F memberi jendela deteksi sebelum gagal fungsional dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (perawatan intrusif berlebih justru dapat memicu cacat baru); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: perawatan intrusif berlebih justru dapat memicu cacat baru; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Manajemen Perawatan dan RCM — perawatan intrusif berlebih justru dapat memicu cacat baru. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: tujuh pertanyaan Moubray menuntun analisis RCM. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Rekayasa Terapan dan Keandalan, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM dengan pakem run-to-failure sah untuk mode tanpa konsekuensi serius; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: tugas: on-condition, restorasi terjadwal, buang terjadwal, failure-finding; kerangka kerja terkait: OEE mengukur ketersediaan, kinerja, dan mutu sekaligus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Manajemen Perawatan dan RCM: tujuh pertanyaan Moubray menuntun analisis RCM. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: perawatan intrusif berlebih justru dapat memicu cacat baru. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem RCM mulai dari fungsi, bukan dari komponen pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: perawatan Berbasis Kondisi: Menutup Loop dengan PDM. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Manajemen Perawatan dan RCM. Kedudukan subbab ini pada cabang Rekayasa Terapan dan Keandalan ditopang oleh pakem OEE mengukur ketersediaan, kinerja, dan mutu sekaligus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
