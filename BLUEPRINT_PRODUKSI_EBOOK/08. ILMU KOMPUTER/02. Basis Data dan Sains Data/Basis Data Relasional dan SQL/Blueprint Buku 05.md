<h1>Desain Database: Normalisasi hingga 3NF</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> Desain database (normalisasi: 1NF, 2NF, 3NF, BCNF; denormalisasi sekilas; ERD; model relasional; surrogate key); aplikasi (desain aplikasi, data warehouse). TIDAK membahas SQL syntax (dibahas di Buku 01)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: desain Database: Normalisasi hingga 3NF untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah; Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF; Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF; Sejarah singkat pemahaman tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok desain database (normalisasi: 1NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme desain database (normalisasi: 1NF dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — desain database (normalisasi: 1NF; BCNF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil desain database (normalisasi: 1NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok kegagalan model desain database (normalisasi: 1NF pada subbab ini</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — desain database (normalisasi: 1NF; BCNF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus desain database (normalisasi: 1NF dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data desain database (normalisasi: 1NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pada akhir subbab, pembaca sanggup membedakan desain database (normalisasi: 1NF dari BCNF dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai desain database (normalisasi: 1NF dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — desain database (normalisasi: 1NF; BCNF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus desain database (normalisasi: 1NF dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data desain database (normalisasi: 1NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") dan subbab berikutnya ("Sejarah singkat pemahaman tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pada akhir subbab, pembaca sanggup membedakan desain database (normalisasi: 1NF dari BCNF dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang desain database (normalisasi: 1NF dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — desain database (normalisasi: 1NF; BCNF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diambil kasus yang memuat desain database (normalisasi: 1NF, lalu desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data desain database (normalisasi: 1NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga desain database (normalisasi: 1NF, 2NF, 3NF, BCNF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") dan subbab berikutnya ("Sintesis sementara mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil desain database (normalisasi: 1NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai desain database (normalisasi: 1NF dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — desain database (normalisasi: 1NF; BCNF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus desain database (normalisasi: 1NF dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data desain database (normalisasi: 1NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF; Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata; Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF; Pertanyaan terbuka terkait desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai desain database (normalisasi: 1NF — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok hubungan dasar desain database (normalisasi: 1NF pada subbab ini</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — desain database (normalisasi: 1NF; BCNF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab berikutnya ("Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ke depan, hasilnya diteruskan ke "Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok desain database (normalisasi: 1NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan desain database (normalisasi: 1NF dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada kasus nyata pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — desain database (normalisasi: 1NF; BCNF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diambil kasus yang memuat desain database (normalisasi: 1NF, lalu desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data desain database (normalisasi: 1NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga desain database (normalisasi: 1NF, 2NF, 3NF, BCNF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") dan subbab berikutnya ("Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, kekeliruan khas pembaca adalah tertukar antara desain database (normalisasi: 1NF dan BCNF, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil desain database (normalisasi: 1NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok kegagalan model desain database (normalisasi: 1NF pada subbab ini</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — desain database (normalisasi: 1NF; BCNF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil desain database (normalisasi: 1NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait desain database (normalisasi: 1NF dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — desain database (normalisasi: 1NF; BCNF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diambil kasus yang memuat desain database (normalisasi: 1NF, lalu desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data desain database (normalisasi: 1NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga desain database (normalisasi: 1NF, 2NF, 3NF, BCNF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") dan subbab berikutnya ("Sintesis sementara mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil desain database (normalisasi: 1NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai desain database (normalisasi: 1NF dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — desain database (normalisasi: 1NF; BCNF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF untuk dipakai pada bab berikutnya, "Bukti dan data mengenai surrogate key)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Bukti dan data mengenai surrogate key)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar surrogate key); Mekanisme surrogate key) langkah demi langkah; Batas keabsahan dan kegagalan model surrogate key); Salah tafsir yang lazim mengenai surrogate key). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai surrogate key) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian bukti dan data mengenai surrogate key). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil surrogate key) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai surrogate key)</li>
    <li>Pokok hubungan dasar surrogate key) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti surrogate key) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — surrogate key) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai surrogate key), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur surrogate key) diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi surrogate key) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus surrogate key) dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada surrogate key), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data surrogate key) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang surrogate key) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai surrogate key). Ruang subbab berikutnya ("Mekanisme surrogate key) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, surrogate key) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai surrogate key). Ke depan, hasilnya diteruskan ke "Mekanisme surrogate key) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil surrogate key) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada surrogate key) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai surrogate key). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ERD memetakan entitas sebelum dekomposisi relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme surrogate key) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian bukti dan data mengenai surrogate key). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil surrogate key) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme surrogate key) langkah demi langkah dalam bukti dan data mengenai surrogate key)</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: surrogate key) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — surrogate key) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai surrogate key), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada surrogate key) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal surrogate key) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai surrogate key) diambil kasus yang memuat surrogate key), lalu surrogate key) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data surrogate key) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga surrogate key) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar surrogate key)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai surrogate key) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada surrogate key), kekeliruan khas pembaca adalah tertukar antara surrogate key) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian bukti dan data mengenai surrogate key). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil surrogate key) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam bukti dan data mengenai surrogate key)</li>
    <li>Pokok kegagalan model surrogate key) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah surrogate key), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — surrogate key) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai surrogate key). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks surrogate key).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada surrogate key), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai surrogate key) yang memuat surrogate key): diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada surrogate key) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada surrogate key) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada surrogate key), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai surrogate key). Ruang subbab sebelumnya ("Mekanisme surrogate key) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme surrogate key) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian bukti dan data mengenai surrogate key). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai surrogate key) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai surrogate key) dalam bukti dan data mengenai surrogate key)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti surrogate key) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (surrogate key)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai surrogate key) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur surrogate key) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi surrogate key) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus surrogate key) dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada surrogate key), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data surrogate key) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang surrogate key) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model surrogate key)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil surrogate key) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada surrogate key) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai surrogate key). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian bukti dan data mengenai surrogate key). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai surrogate key) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang surrogate key) dalam bukti dan data mengenai surrogate key)</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: surrogate key) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — surrogate key) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai surrogate key). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada surrogate key) bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal surrogate key) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai surrogate key) diambil kasus yang memuat surrogate key), lalu surrogate key) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data surrogate key) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga surrogate key) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai surrogate key)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai surrogate key) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian bukti dan data mengenai surrogate key). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok surrogate key) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan surrogate key) dalam bukti dan data mengenai surrogate key)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah surrogate key), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — surrogate key) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai surrogate key). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks surrogate key).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada surrogate key), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai surrogate key) yang memuat surrogate key): diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada surrogate key) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada surrogate key) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada surrogate key), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang surrogate key)") dan subbab berikutnya ("Sintesis sementara mengenai surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada surrogate key) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian bukti dan data mengenai surrogate key). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok surrogate key) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai surrogate key) dalam bukti dan data mengenai surrogate key)</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: surrogate key) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (surrogate key)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai surrogate key) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada surrogate key) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal surrogate key) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai surrogate key) diambil kasus yang memuat surrogate key), lalu surrogate key) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data surrogate key) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga surrogate key) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai surrogate key) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse)". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai surrogate key) dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (desain aplikasi, data warehouse); Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata; Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain aplikasi dari data warehouse) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (desain aplikasi dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain aplikasi, data warehouse) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain aplikasi; data warehouse) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain aplikasi, data warehouse) bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain aplikasi, data warehouse) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) diambil kasus yang memuat aplikasi (desain aplikasi, lalu aplikasi (desain aplikasi, data warehouse) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain aplikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain aplikasi, data warehouse) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain aplikasi, data warehouse) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain aplikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (desain aplikasi pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain aplikasi, data warehouse) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (desain aplikasi; data warehouse) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain aplikasi, data warehouse) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain aplikasi, data warehouse) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) diambil kasus yang memuat aplikasi (desain aplikasi, lalu aplikasi (desain aplikasi, data warehouse) dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain aplikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain aplikasi, data warehouse) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain aplikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain aplikasi dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain aplikasi, data warehouse) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain aplikasi; data warehouse) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain aplikasi, data warehouse) bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain aplikasi, data warehouse) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) diambil kasus yang memuat aplikasi (desain aplikasi, lalu aplikasi (desain aplikasi, data warehouse) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain aplikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain aplikasi, data warehouse) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (desain aplikasi, data warehouse)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (desain aplikasi, data warehouse), kekeliruan khas pembaca adalah tertukar antara aplikasi (desain aplikasi dan data warehouse), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain aplikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (desain aplikasi dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain aplikasi, data warehouse), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain aplikasi; data warehouse) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain aplikasi, data warehouse).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) yang memuat aplikasi (desain aplikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (desain aplikasi, data warehouse) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain aplikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain aplikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (desain aplikasi dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain aplikasi, data warehouse) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Istilah penyusunnya — aplikasi (desain aplikasi; data warehouse) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain aplikasi, data warehouse) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain aplikasi, data warehouse) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) diambil kasus yang memuat aplikasi (desain aplikasi, lalu aplikasi (desain aplikasi, data warehouse) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain aplikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain aplikasi, data warehouse) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (desain aplikasi, data warehouse), kekeliruan khas pembaca adalah tertukar antara aplikasi (desain aplikasi dan data warehouse), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain aplikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain aplikasi, data warehouse) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi (desain aplikasi; data warehouse) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain aplikasi, data warehouse) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain aplikasi, data warehouse) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) diambil kasus yang memuat aplikasi (desain aplikasi, lalu aplikasi (desain aplikasi, data warehouse) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain aplikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain aplikasi, data warehouse) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan model relasional". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (desain aplikasi, data warehouse) dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Contoh penerapan gagasan model relasional</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian model relasional dan kedudukannya dalam bab ini; Mekanisme model relasional langkah demi langkah; Penerapan model relasional pada kasus nyata; Pertanyaan terbuka terkait model relasional. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan model relasional sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian model relasional dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian contoh penerapan gagasan model relasional. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok model relasional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian model relasional dalam contoh penerapan gagasan model relasional</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: model relasional dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Istilah penyusunnya — model relasional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan model relasional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada model relasional bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal model relasional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan model relasional diambil kasus yang memuat model relasional, lalu model relasional dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data model relasional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga model relasional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan model relasional. Ruang subbab berikutnya ("Mekanisme model relasional langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, model relasional meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan model relasional. Ke depan, hasilnya diteruskan ke "Mekanisme model relasional langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan model relasional dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme model relasional langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian contoh penerapan gagasan model relasional. Pada akhir subbab, pembaca sanggup membedakan model relasional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan model relasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme model relasional langkah demi langkah dalam contoh penerapan gagasan model relasional</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah model relasional, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks model relasional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada model relasional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan model relasional yang memuat model relasional: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada model relasional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada model relasional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada model relasional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan model relasional. Ruang subbab sebelumnya ("Pengertian model relasional dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan model relasional pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian model relasional dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan model relasional pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada model relasional ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan model relasional pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian contoh penerapan gagasan model relasional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai model relasional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan model relasional pada kasus nyata dalam contoh penerapan gagasan model relasional</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: model relasional dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — model relasional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan model relasional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada model relasional bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal model relasional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan model relasional diambil kasus yang memuat model relasional, lalu model relasional dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data model relasional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga model relasional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan model relasional. Ruang subbab sebelumnya ("Mekanisme model relasional langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme model relasional langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan model relasional dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada model relasional, kekeliruan khas pembaca adalah tertukar antara model relasional dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian contoh penerapan gagasan model relasional. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil model relasional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait model relasional dalam contoh penerapan gagasan model relasional</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti model relasional sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (model relasional) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan model relasional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur model relasional diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi model relasional pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus model relasional dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada model relasional, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data model relasional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang model relasional dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan model relasional. Ruang subbab sebelumnya ("Penerapan model relasional pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan model relasional pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil model relasional sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian contoh penerapan gagasan model relasional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai model relasional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang model relasional dalam contoh penerapan gagasan model relasional</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah model relasional, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks model relasional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada model relasional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan model relasional yang memuat model relasional: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada model relasional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada model relasional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada model relasional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan model relasional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait model relasional") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian contoh penerapan gagasan model relasional. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil model relasional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan model relasional dalam contoh penerapan gagasan model relasional</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah model relasional, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — model relasional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan model relasional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks model relasional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada model relasional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan model relasional yang memuat model relasional: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada model relasional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada model relasional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada model relasional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan model relasional. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan model relasional untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada model relasional". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada model relasional ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Besaran dan hubungan kunci pada model relasional</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian model relasional dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar model relasional; Bukti, data, dan contoh pendukung model relasional; Teknik pengukuran yang terkait dengan model relasional. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada model relasional sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian model relasional dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian besaran dan hubungan kunci pada model relasional. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok model relasional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian model relasional dalam besaran dan hubungan kunci pada model relasional</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: model relasional dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (model relasional) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada model relasional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada model relasional bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal model relasional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada model relasional diambil kasus yang memuat model relasional, lalu model relasional dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data model relasional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga model relasional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada model relasional. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, model relasional meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada model relasional. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada model relasional dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian besaran dan hubungan kunci pada model relasional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai model relasional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada model relasional</li>
    <li>Pokok hubungan dasar model relasional pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti model relasional sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (model relasional) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada model relasional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur model relasional diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi model relasional pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus model relasional dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada model relasional, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data model relasional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang model relasional dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada model relasional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian model relasional dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian model relasional dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil model relasional sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada model relasional rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada model relasional. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kunci kandidat adalah calon kunci primer relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian besaran dan hubungan kunci pada model relasional. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil model relasional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam besaran dan hubungan kunci pada model relasional</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung model relasional pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah model relasional, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (model relasional) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada model relasional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks model relasional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada model relasional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada model relasional yang memuat model relasional: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada model relasional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada model relasional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada model relasional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada model relasional. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar model relasional") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian besaran dan hubungan kunci pada model relasional. Pada akhir subbab, pembaca sanggup membedakan model relasional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada model relasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan model relasional dalam besaran dan hubungan kunci pada model relasional</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: model relasional dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada model relasional bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal model relasional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada model relasional diambil kasus yang memuat model relasional, lalu model relasional dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data model relasional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga model relasional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada model relasional. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung model relasional") dan subbab berikutnya ("Sintesis sementara mengenai model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada model relasional dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada model relasional, kekeliruan khas pembaca adalah tertukar antara model relasional dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian besaran dan hubungan kunci pada model relasional. Pada akhir subbab, pembaca sanggup membedakan model relasional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada model relasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai model relasional dalam besaran dan hubungan kunci pada model relasional</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti model relasional sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur model relasional diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi model relasional pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus model relasional dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada model relasional, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data model relasional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang model relasional dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada model relasional. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada model relasional untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada surrogate key)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil model relasional sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Besaran dan hubungan kunci pada surrogate key)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian surrogate key) dan kedudukannya dalam bab ini; Mekanisme surrogate key) langkah demi langkah; Penerapan surrogate key) pada kasus nyata; Batas keabsahan dan kegagalan model surrogate key). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada surrogate key) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian surrogate key) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian besaran dan hubungan kunci pada surrogate key). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai surrogate key) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian surrogate key) dalam besaran dan hubungan kunci pada surrogate key)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah surrogate key), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (surrogate key)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada surrogate key) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks surrogate key).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada surrogate key), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada surrogate key) yang memuat surrogate key): diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada surrogate key) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada surrogate key) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada surrogate key), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme surrogate key) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, surrogate key) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada surrogate key). Ke depan, hasilnya diteruskan ke "Mekanisme surrogate key) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme surrogate key) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian besaran dan hubungan kunci pada surrogate key). Pada akhir subbab, pembaca sanggup membedakan surrogate key) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada surrogate key).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme surrogate key) langkah demi langkah dalam besaran dan hubungan kunci pada surrogate key)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: surrogate key) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — surrogate key) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada surrogate key). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada surrogate key) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal surrogate key) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada surrogate key) diambil kasus yang memuat surrogate key), lalu surrogate key) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data surrogate key) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga surrogate key) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian surrogate key) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan surrogate key) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian surrogate key) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan surrogate key) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada surrogate key) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada surrogate key), kekeliruan khas pembaca adalah tertukar antara surrogate key) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan surrogate key) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian besaran dan hubungan kunci pada surrogate key). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok surrogate key) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan surrogate key) pada kasus nyata dalam besaran dan hubungan kunci pada surrogate key)</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: surrogate key) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — surrogate key) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada surrogate key), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada surrogate key) bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal surrogate key) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada surrogate key) diambil kasus yang memuat surrogate key), lalu surrogate key) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data surrogate key) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga surrogate key) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada surrogate key). Ruang subbab sebelumnya ("Mekanisme surrogate key) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme surrogate key) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada surrogate key) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada surrogate key), kekeliruan khas pembaca adalah tertukar antara surrogate key) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian besaran dan hubungan kunci pada surrogate key). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai surrogate key) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam besaran dan hubungan kunci pada surrogate key)</li>
    <li>Pokok kegagalan model surrogate key) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: surrogate key) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — surrogate key) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada surrogate key). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada surrogate key) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal surrogate key) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada surrogate key) diambil kasus yang memuat surrogate key), lalu surrogate key) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data surrogate key) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga surrogate key) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan surrogate key) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan surrogate key) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada surrogate key) dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian besaran dan hubungan kunci pada surrogate key). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai surrogate key) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan surrogate key) dalam besaran dan hubungan kunci pada surrogate key)</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: surrogate key) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (surrogate key)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada surrogate key) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada surrogate key) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal surrogate key) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada surrogate key) diambil kasus yang memuat surrogate key), lalu surrogate key) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data surrogate key) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga surrogate key) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model surrogate key)") dan subbab berikutnya ("Sintesis sementara mengenai surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada surrogate key) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada surrogate key), kekeliruan khas pembaca adalah tertukar antara surrogate key) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian besaran dan hubungan kunci pada surrogate key). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai surrogate key) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai surrogate key) dalam besaran dan hubungan kunci pada surrogate key)</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: surrogate key) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — surrogate key) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada surrogate key). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada surrogate key) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal surrogate key) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada surrogate key) diambil kasus yang memuat surrogate key), lalu surrogate key) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data surrogate key) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga surrogate key) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada surrogate key) untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada surrogate key) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini; Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata; Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse); Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain aplikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (desain aplikasi dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain aplikasi, data warehouse) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain aplikasi; data warehouse) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain aplikasi, data warehouse) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain aplikasi, data warehouse) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain aplikasi dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada aplikasi (desain aplikasi, data warehouse), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain aplikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain aplikasi, data warehouse) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain aplikasi, data warehouse) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain aplikasi, data warehouse) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain aplikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain aplikasi dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata</li>
    <li>Pokok data warehouse) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain aplikasi, data warehouse) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (aplikasi (desain aplikasi; data warehouse)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain aplikasi, data warehouse) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain aplikasi, data warehouse) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain aplikasi dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada aplikasi (desain aplikasi, data warehouse), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain aplikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain aplikasi, data warehouse) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain aplikasi, data warehouse) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (desain aplikasi, data warehouse) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain aplikasi dari data warehouse) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (desain aplikasi dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain aplikasi, data warehouse) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (aplikasi (desain aplikasi; data warehouse)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain aplikasi, data warehouse) diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain aplikasi, data warehouse) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain aplikasi dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada aplikasi (desain aplikasi, data warehouse), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain aplikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain aplikasi, data warehouse) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain aplikasi, data warehouse) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain aplikasi dari data warehouse) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain aplikasi dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain aplikasi, data warehouse) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (aplikasi (desain aplikasi; data warehouse)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain aplikasi, data warehouse) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain aplikasi, data warehouse) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata diambil kasus yang memuat aplikasi (desain aplikasi, lalu aplikasi (desain aplikasi, data warehouse) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain aplikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain aplikasi, data warehouse) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain aplikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (desain aplikasi dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain aplikasi, data warehouse) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (aplikasi (desain aplikasi; data warehouse)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain aplikasi, data warehouse) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain aplikasi, data warehouse) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain aplikasi dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada aplikasi (desain aplikasi, data warehouse), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain aplikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain aplikasi, data warehouse) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain aplikasi, data warehouse) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (desain aplikasi, data warehouse) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain aplikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain aplikasi, data warehouse), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (aplikasi (desain aplikasi; data warehouse)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain aplikasi, data warehouse).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata yang memuat aplikasi (desain aplikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada aplikasi (desain aplikasi, data warehouse) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain aplikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi (desain aplikasi, data warehouse) pada sistem nyata untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (desain aplikasi, data warehouse); Mekanisme aplikasi (desain aplikasi, data warehouse) langkah demi langkah; Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain aplikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (desain aplikasi dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain aplikasi, data warehouse) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain aplikasi; data warehouse) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain aplikasi, data warehouse) diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain aplikasi, data warehouse) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain aplikasi dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada aplikasi (desain aplikasi, data warehouse), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain aplikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain aplikasi, data warehouse) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain aplikasi, data warehouse) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain aplikasi, data warehouse) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain aplikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok hubungan dasar aplikasi (desain aplikasi pada subbab ini</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain aplikasi, data warehouse) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi (desain aplikasi; data warehouse)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain aplikasi, data warehouse) bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain aplikasi, data warehouse) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse) diambil kasus yang memuat aplikasi (desain aplikasi, lalu aplikasi (desain aplikasi, data warehouse) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain aplikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain aplikasi, data warehouse) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme aplikasi (desain aplikasi, data warehouse) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (desain aplikasi, data warehouse) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse) dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (desain aplikasi, data warehouse), kekeliruan khas pembaca adalah tertukar antara aplikasi (desain aplikasi dan data warehouse), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme aplikasi (desain aplikasi, data warehouse) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain aplikasi dari data warehouse) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain aplikasi dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain aplikasi, data warehouse), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain aplikasi; data warehouse) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain aplikasi, data warehouse).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse) yang memuat aplikasi (desain aplikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada aplikasi (desain aplikasi, data warehouse) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain aplikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (desain aplikasi, data warehouse)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (desain aplikasi, data warehouse) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain aplikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (desain aplikasi dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain aplikasi, data warehouse) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — aplikasi (desain aplikasi; data warehouse) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain aplikasi, data warehouse) diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain aplikasi, data warehouse) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain aplikasi dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada aplikasi (desain aplikasi, data warehouse), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain aplikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain aplikasi, data warehouse) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Mekanisme aplikasi (desain aplikasi, data warehouse) langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (desain aplikasi, data warehouse) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain aplikasi, data warehouse) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain aplikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain aplikasi dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain aplikasi, data warehouse), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (desain aplikasi; data warehouse) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain aplikasi, data warehouse).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse) yang memuat aplikasi (desain aplikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada aplikasi (desain aplikasi, data warehouse) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain aplikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi (desain aplikasi, data warehouse) untuk dipakai pada bab berikutnya, "Model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF; Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah; Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok desain database (normalisasi: 1NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian desain database (normalisasi: 1NF dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — desain database (normalisasi: 1NF; BCNF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diambil kasus yang memuat desain database (normalisasi: 1NF, lalu desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data desain database (normalisasi: 1NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga desain database (normalisasi: 1NF, 2NF, 3NF, BCNF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF meletakkan bekal bagi seluruh rangkaian model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok desain database (normalisasi: 1NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok hubungan dasar desain database (normalisasi: 1NF pada subbab ini</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — desain database (normalisasi: 1NF; BCNF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Pengertian desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok desain database (normalisasi: 1NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme desain database (normalisasi: 1NF dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — desain database (normalisasi: 1NF; BCNF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") dan subbab berikutnya ("Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil desain database (normalisasi: 1NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan desain database (normalisasi: 1NF dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — desain database (normalisasi: 1NF; BCNF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus desain database (normalisasi: 1NF dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data desain database (normalisasi: 1NF yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil desain database (normalisasi: 1NF dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai desain database (normalisasi: 1NF dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (desain database (normalisasi: 1NF; BCNF) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok desain database (normalisasi: 1NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai desain database (normalisasi: 1NF dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — desain database (normalisasi: 1NF; BCNF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk desain database (normalisasi: 1NF, 2NF, 3NF, BCNF untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF; Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah; Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pada akhir subbab, pembaca sanggup membedakan desain database (normalisasi: 1NF dari BCNF dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian desain database (normalisasi: 1NF dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (desain database (normalisasi: 1NF; BCNF) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diambil kasus yang memuat desain database (normalisasi: 1NF, lalu desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data desain database (normalisasi: 1NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga desain database (normalisasi: 1NF, 2NF, 3NF, BCNF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Pada akhir subbab, pembaca sanggup membedakan desain database (normalisasi: 1NF dari BCNF dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok hubungan dasar desain database (normalisasi: 1NF pada subbab ini</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (desain database (normalisasi: 1NF; BCNF) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Pengertian desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok desain database (normalisasi: 1NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme desain database (normalisasi: 1NF dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — desain database (normalisasi: 1NF; BCNF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") dan subbab berikutnya ("Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai desain database (normalisasi: 1NF — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok kegagalan model desain database (normalisasi: 1NF pada subbab ini</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — desain database (normalisasi: 1NF; BCNF — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diambil kasus yang memuat desain database (normalisasi: 1NF, lalu desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data desain database (normalisasi: 1NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga desain database (normalisasi: 1NF, 2NF, 3NF, BCNF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme desain database (normalisasi: 1NF, 2NF, 3NF, BCNF langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok desain database (normalisasi: 1NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai desain database (normalisasi: 1NF dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (desain database (normalisasi: 1NF; BCNF) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF diambil kasus yang memuat desain database (normalisasi: 1NF, lalu desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data desain database (normalisasi: 1NF dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga desain database (normalisasi: 1NF, 2NF, 3NF, BCNF harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") dan subbab berikutnya ("Pertanyaan terbuka terkait desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait desain database (normalisasi: 1NF, 2NF, 3NF, BCNF", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, kekeliruan khas pembaca adalah tertukar antara desain database (normalisasi: 1NF dan BCNF, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan desain database (normalisasi: 1NF, 2NF, 3NF, BCNF secara tepat dalam rangkaian perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok desain database (normalisasi: 1NF tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait desain database (normalisasi: 1NF dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF</li>
    <li>Pokok BCNF pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — desain database (normalisasi: 1NF; BCNF — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks desain database (normalisasi: 1NF, 2NF, 3NF, BCNF.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF yang memuat desain database (normalisasi: 1NF: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada desain database (normalisasi: 1NF diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada desain database (normalisasi: 1NF, 2NF, 3NF, BCNF, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai desain database (normalisasi: 1NF, 2NF, 3NF, BCNF" sebagai bekal masuk; tanpa bekal itu, desain database (normalisasi: 1NF, 2NF, 3NF, BCNF kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami desain database (normalisasi: 1NF, 2NF, 3NF, BCNF untuk dipakai pada bab berikutnya, "Surrogate key)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Surrogate key)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar surrogate key); Mekanisme surrogate key) langkah demi langkah; Penerapan surrogate key) pada kasus nyata; Batas keabsahan dan kegagalan model surrogate key). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan surrogate key) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian surrogate key). Pada akhir subbab, pembaca sanggup membedakan surrogate key) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam surrogate key).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam surrogate key)</li>
    <li>Pokok hubungan dasar surrogate key) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah surrogate key), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (surrogate key)) diurai lebih dulu, sebab kekeliruan pada surrogate key) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks surrogate key).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada surrogate key), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang surrogate key) yang memuat surrogate key): diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada surrogate key) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada surrogate key) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada surrogate key), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam surrogate key). Ruang subbab berikutnya ("Mekanisme surrogate key) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, surrogate key) meletakkan bekal bagi seluruh rangkaian surrogate key). Ke depan, hasilnya diteruskan ke "Mekanisme surrogate key) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada surrogate key) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme surrogate key) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian surrogate key). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil surrogate key) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme surrogate key) langkah demi langkah dalam surrogate key)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti surrogate key) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — surrogate key) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam surrogate key). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur surrogate key) diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi surrogate key) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus surrogate key) dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada surrogate key), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data surrogate key) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang surrogate key) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam surrogate key). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar surrogate key)") dan subbab berikutnya ("Penerapan surrogate key) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan surrogate key) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil surrogate key) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada surrogate key) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam surrogate key). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan parsial pada kunci melanggar 2NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan surrogate key) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian surrogate key). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok surrogate key) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan surrogate key) pada kasus nyata dalam surrogate key)</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti surrogate key) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — surrogate key) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di surrogate key), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur surrogate key) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi surrogate key) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus surrogate key) dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada surrogate key), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data surrogate key) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang surrogate key) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam surrogate key). Ruang subbab sebelumnya ("Mekanisme surrogate key) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme surrogate key) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil surrogate key) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada surrogate key) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam surrogate key). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian surrogate key). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok surrogate key) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam surrogate key)</li>
    <li>Pokok kegagalan model surrogate key) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti surrogate key) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — surrogate key) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam surrogate key). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur surrogate key) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi surrogate key) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus surrogate key) dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada surrogate key), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data surrogate key) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang surrogate key) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan surrogate key) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan surrogate key) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil surrogate key) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian surrogate key). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok surrogate key) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai surrogate key) dalam surrogate key)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah surrogate key), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — surrogate key) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di surrogate key), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks surrogate key).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada surrogate key), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang surrogate key) yang memuat surrogate key): diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada surrogate key) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada surrogate key) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada surrogate key), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini surrogate key) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal surrogate key) untuk dipakai pada bab berikutnya, "Mekanisme di balik surrogate key)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Mekanisme di balik surrogate key)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian surrogate key) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung surrogate key); Penerapan surrogate key) pada kasus nyata; Batas keabsahan dan kegagalan model surrogate key). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik surrogate key) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian surrogate key) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian mekanisme di balik surrogate key). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil surrogate key) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian surrogate key) dalam mekanisme di balik surrogate key)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti surrogate key) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — surrogate key) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik surrogate key), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur surrogate key) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi surrogate key) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus surrogate key) dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada surrogate key), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data surrogate key) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang surrogate key) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik surrogate key). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, surrogate key) meletakkan bekal bagi seluruh rangkaian mekanisme di balik surrogate key). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil surrogate key) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian mekanisme di balik surrogate key). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil surrogate key) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik surrogate key)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung surrogate key) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah surrogate key), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (surrogate key)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik surrogate key) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks surrogate key).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada surrogate key), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik surrogate key) yang memuat surrogate key): diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada surrogate key) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada surrogate key) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada surrogate key), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik surrogate key). Ruang subbab sebelumnya ("Pengertian surrogate key) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan surrogate key) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian surrogate key) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan surrogate key) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan surrogate key) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian mekanisme di balik surrogate key). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai surrogate key) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan surrogate key) pada kasus nyata dalam mekanisme di balik surrogate key)</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: surrogate key) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — surrogate key) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik surrogate key). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada surrogate key) bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal surrogate key) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik surrogate key) diambil kasus yang memuat surrogate key), lalu surrogate key) dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data surrogate key) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga surrogate key) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik surrogate key). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung surrogate key)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik surrogate key) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada surrogate key), kekeliruan khas pembaca adalah tertukar antara surrogate key) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian mekanisme di balik surrogate key). Pada akhir subbab, pembaca sanggup membedakan surrogate key) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik surrogate key).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik surrogate key)</li>
    <li>Pokok kegagalan model surrogate key) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti surrogate key) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — surrogate key) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik surrogate key), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur surrogate key) diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi surrogate key) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus surrogate key) dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada surrogate key), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data surrogate key) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang surrogate key) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik surrogate key). Ruang subbab sebelumnya ("Penerapan surrogate key) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan surrogate key) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil surrogate key) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian mekanisme di balik surrogate key). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai surrogate key) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang surrogate key) dalam mekanisme di balik surrogate key)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: surrogate key) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — surrogate key) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik surrogate key), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada surrogate key) bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal surrogate key) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik surrogate key) diambil kasus yang memuat surrogate key), lalu surrogate key) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data surrogate key) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga surrogate key) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik surrogate key). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model surrogate key)") dan subbab berikutnya ("Sintesis sementara mengenai surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai surrogate key)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik surrogate key) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai surrogate key)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan surrogate key) secara tepat dalam rangkaian mekanisme di balik surrogate key). Pada akhir subbab, pembaca sanggup membedakan surrogate key) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik surrogate key).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai surrogate key) dalam mekanisme di balik surrogate key)</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah surrogate key), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — surrogate key) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik surrogate key). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks surrogate key).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada surrogate key), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik surrogate key) yang memuat surrogate key): diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada surrogate key) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada surrogate key) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada surrogate key), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik surrogate key). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang surrogate key)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang surrogate key)" sebagai bekal masuk; tanpa bekal itu, surrogate key) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik surrogate key) untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini; Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (desain aplikasi, data warehouse); Salah tafsir yang lazim mengenai aplikasi (desain aplikasi, data warehouse). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain aplikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (desain aplikasi dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain aplikasi, data warehouse) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi (desain aplikasi; data warehouse)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain aplikasi, data warehouse) diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain aplikasi, data warehouse) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain aplikasi dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada aplikasi (desain aplikasi, data warehouse), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain aplikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain aplikasi, data warehouse) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain aplikasi, data warehouse) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain aplikasi, data warehouse) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain aplikasi dari data warehouse) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain aplikasi dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain aplikasi, data warehouse) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi (desain aplikasi; data warehouse)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain aplikasi, data warehouse) bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain aplikasi, data warehouse) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) diambil kasus yang memuat aplikasi (desain aplikasi, lalu aplikasi (desain aplikasi, data warehouse) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain aplikasi dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain aplikasi, data warehouse) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (desain aplikasi, data warehouse) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (desain aplikasi, data warehouse), kekeliruan khas pembaca adalah tertukar antara aplikasi (desain aplikasi dan data warehouse), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain aplikasi tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok kegagalan model aplikasi (desain aplikasi pada subbab ini</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain aplikasi, data warehouse) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain aplikasi; data warehouse) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain aplikasi, data warehouse) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain aplikasi, data warehouse) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain aplikasi dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada aplikasi (desain aplikasi, data warehouse), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain aplikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain aplikasi, data warehouse) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (desain aplikasi, data warehouse) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain aplikasi, data warehouse) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain aplikasi — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (desain aplikasi dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain aplikasi, data warehouse), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi (desain aplikasi; data warehouse) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain aplikasi, data warehouse).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) yang memuat aplikasi (desain aplikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada aplikasi (desain aplikasi, data warehouse) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain aplikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (desain aplikasi, data warehouse)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (desain aplikasi, data warehouse) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain aplikasi dari data warehouse) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (desain aplikasi dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain aplikasi, data warehouse), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi (desain aplikasi; data warehouse) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain aplikasi, data warehouse).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) yang memuat aplikasi (desain aplikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (desain aplikasi, data warehouse) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain aplikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (desain aplikasi, data warehouse)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain aplikasi dari data warehouse) dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain aplikasi dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain aplikasi, data warehouse), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi (desain aplikasi; data warehouse) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain aplikasi, data warehouse).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) yang memuat aplikasi (desain aplikasi: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada aplikasi (desain aplikasi, data warehouse) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain aplikasi diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain aplikasi, data warehouse), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Teknik pengukuran yang terkait dengan aplikasi (desain aplikasi, data warehouse)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain aplikasi, data warehouse) secara tepat dalam rangkaian pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain aplikasi dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (desain aplikasi dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse)</li>
    <li>Pokok data warehouse) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain aplikasi, data warehouse) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi (desain aplikasi; data warehouse)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain aplikasi, data warehouse) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain aplikasi, data warehouse) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain aplikasi dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada aplikasi (desain aplikasi, data warehouse), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain aplikasi yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain aplikasi, data warehouse) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (desain aplikasi, data warehouse)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain aplikasi, data warehouse) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse) untuk dipakai pada bab berikutnya, "Model teoretis untuk model relasional". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain aplikasi, data warehouse) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (desain aplikasi, data warehouse) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pertanyaan terbuka seputar aplikasi (desain aplikasi, data warehouse). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Model teoretis untuk model relasional</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian model relasional dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar model relasional; Mekanisme model relasional langkah demi langkah; Bukti, data, dan contoh pendukung model relasional. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk model relasional sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian model relasional dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian model teoretis untuk model relasional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai model relasional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian model relasional dalam model teoretis untuk model relasional</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah model relasional, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks model relasional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada model relasional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk model relasional yang memuat model relasional: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada model relasional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada model relasional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada model relasional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk model relasional. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, model relasional meletakkan bekal bagi seluruh rangkaian model teoretis untuk model relasional. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian model teoretis untuk model relasional. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil model relasional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk model relasional</li>
    <li>Pokok hubungan dasar model relasional pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti model relasional sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (model relasional) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk model relasional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur model relasional diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi model relasional pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus model relasional dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada model relasional, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data model relasional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang model relasional dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk model relasional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian model relasional dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme model relasional langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian model relasional dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme model relasional langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil model relasional sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada model relasional rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk model relasional. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme model relasional langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian model teoretis untuk model relasional. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil model relasional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme model relasional langkah demi langkah dalam model teoretis untuk model relasional</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: model relasional dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — model relasional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk model relasional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada model relasional bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal model relasional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk model relasional diambil kasus yang memuat model relasional, lalu model relasional dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data model relasional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga model relasional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk model relasional. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar model relasional") dan subbab berikutnya ("Bukti, data, dan contoh pendukung model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk model relasional dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada model relasional, kekeliruan khas pembaca adalah tertukar antara model relasional dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian model teoretis untuk model relasional. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil model relasional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk model relasional</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung model relasional pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti model relasional sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (model relasional) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk model relasional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur model relasional diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi model relasional pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus model relasional dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada model relasional, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data model relasional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang model relasional dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk model relasional. Ruang subbab sebelumnya ("Mekanisme model relasional langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme model relasional langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil model relasional sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian model teoretis untuk model relasional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai model relasional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai model relasional dalam model teoretis untuk model relasional</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah model relasional, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (model relasional) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk model relasional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks model relasional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada model relasional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk model relasional yang memuat model relasional: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada model relasional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada model relasional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada model relasional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk model relasional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung model relasional") dan subbab berikutnya ("Sejarah singkat pemahaman tentang model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada model relasional ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian model teoretis untuk model relasional. Pada akhir subbab, pembaca sanggup membedakan model relasional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk model relasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang model relasional dalam model teoretis untuk model relasional</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah model relasional, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Istilah penyusunnya — model relasional — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk model relasional. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks model relasional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada model relasional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk model relasional yang memuat model relasional: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada model relasional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada model relasional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada model relasional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk model relasional. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai model relasional") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian model teoretis untuk model relasional. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok model relasional tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam model relasional dalam model teoretis untuk model relasional</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: model relasional dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada model relasional bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal model relasional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk model relasional diambil kasus yang memuat model relasional, lalu model relasional dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data model relasional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga model relasional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk model relasional. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk model relasional untuk dipakai pada bab berikutnya, "Pendalaman: denormalisasi sekilas". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk model relasional dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: denormalisasi sekilas</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian denormalisasi sekilas dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar denormalisasi sekilas; Mekanisme denormalisasi sekilas langkah demi langkah; Penerapan denormalisasi sekilas pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: denormalisasi sekilas sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian denormalisasi sekilas dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian pendalaman: denormalisasi sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok denormalisasi sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian denormalisasi sekilas dalam pendalaman: denormalisasi sekilas</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti denormalisasi sekilas sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (denormalisasi sekilas) diurai lebih dulu, sebab kekeliruan pada pendalaman: denormalisasi sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur denormalisasi sekilas diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi denormalisasi sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus denormalisasi sekilas dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada denormalisasi sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data denormalisasi sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang denormalisasi sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: denormalisasi sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, denormalisasi sekilas meletakkan bekal bagi seluruh rangkaian pendalaman: denormalisasi sekilas. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar denormalisasi sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil denormalisasi sekilas sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar denormalisasi sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian pendalaman: denormalisasi sekilas. Pada akhir subbab, pembaca sanggup membedakan denormalisasi sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: denormalisasi sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: denormalisasi sekilas</li>
    <li>Pokok hubungan dasar denormalisasi sekilas pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti denormalisasi sekilas sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — denormalisasi sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: denormalisasi sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur denormalisasi sekilas diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi denormalisasi sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus denormalisasi sekilas dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada denormalisasi sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data denormalisasi sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang denormalisasi sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: denormalisasi sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian denormalisasi sekilas dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme denormalisasi sekilas langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian denormalisasi sekilas dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme denormalisasi sekilas langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil denormalisasi sekilas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada denormalisasi sekilas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: denormalisasi sekilas. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BCNF memperketat syarat setiap determinan adalah kunci, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme denormalisasi sekilas langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian pendalaman: denormalisasi sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok denormalisasi sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme denormalisasi sekilas langkah demi langkah dalam pendalaman: denormalisasi sekilas</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: denormalisasi sekilas dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (denormalisasi sekilas) diurai lebih dulu, sebab kekeliruan pada pendalaman: denormalisasi sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada denormalisasi sekilas bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal denormalisasi sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: denormalisasi sekilas diambil kasus yang memuat denormalisasi sekilas, lalu denormalisasi sekilas dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data denormalisasi sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga denormalisasi sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: denormalisasi sekilas. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar denormalisasi sekilas") dan subbab berikutnya ("Penerapan denormalisasi sekilas pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar denormalisasi sekilas" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan denormalisasi sekilas pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pendalaman: denormalisasi sekilas dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada denormalisasi sekilas, kekeliruan khas pembaca adalah tertukar antara denormalisasi sekilas dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan denormalisasi sekilas pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian pendalaman: denormalisasi sekilas. Pada akhir subbab, pembaca sanggup membedakan denormalisasi sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: denormalisasi sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan denormalisasi sekilas pada kasus nyata dalam pendalaman: denormalisasi sekilas</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah denormalisasi sekilas, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — denormalisasi sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: denormalisasi sekilas. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks denormalisasi sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada denormalisasi sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: denormalisasi sekilas yang memuat denormalisasi sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada denormalisasi sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada denormalisasi sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada denormalisasi sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: denormalisasi sekilas dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme denormalisasi sekilas langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme denormalisasi sekilas langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai denormalisasi sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada denormalisasi sekilas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan transitif melanggar 3NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai denormalisasi sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian pendalaman: denormalisasi sekilas. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai denormalisasi sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai denormalisasi sekilas dalam pendalaman: denormalisasi sekilas</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: denormalisasi sekilas dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (denormalisasi sekilas) diurai lebih dulu, sebab kekeliruan pada pendalaman: denormalisasi sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada denormalisasi sekilas bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal denormalisasi sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: denormalisasi sekilas diambil kasus yang memuat denormalisasi sekilas, lalu denormalisasi sekilas dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data denormalisasi sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga denormalisasi sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: denormalisasi sekilas. Ruang subbab sebelumnya ("Penerapan denormalisasi sekilas pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan denormalisasi sekilas pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan denormalisasi sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pendalaman: denormalisasi sekilas dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada denormalisasi sekilas, kekeliruan khas pembaca adalah tertukar antara denormalisasi sekilas dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan denormalisasi sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian pendalaman: denormalisasi sekilas. Pada akhir subbab, pembaca sanggup membedakan denormalisasi sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: denormalisasi sekilas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan denormalisasi sekilas dalam pendalaman: denormalisasi sekilas</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: denormalisasi sekilas dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — denormalisasi sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: denormalisasi sekilas, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada denormalisasi sekilas bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal denormalisasi sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: denormalisasi sekilas diambil kasus yang memuat denormalisasi sekilas, lalu denormalisasi sekilas dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data denormalisasi sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga denormalisasi sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: denormalisasi sekilas. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai denormalisasi sekilas") dan subbab berikutnya ("Sintesis sementara mengenai denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai denormalisasi sekilas" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai denormalisasi sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pendalaman: denormalisasi sekilas dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada denormalisasi sekilas, kekeliruan khas pembaca adalah tertukar antara denormalisasi sekilas dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai denormalisasi sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian pendalaman: denormalisasi sekilas. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok denormalisasi sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai denormalisasi sekilas dalam pendalaman: denormalisasi sekilas</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah denormalisasi sekilas, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (denormalisasi sekilas) diurai lebih dulu, sebab kekeliruan pada pendalaman: denormalisasi sekilas umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks denormalisasi sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada denormalisasi sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: denormalisasi sekilas yang memuat denormalisasi sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada denormalisasi sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada denormalisasi sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada denormalisasi sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: denormalisasi sekilas. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan denormalisasi sekilas" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: denormalisasi sekilas untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang model relasional". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Batas keabsahan uraian tentang model relasional</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme model relasional langkah demi langkah; Penerapan model relasional pada kasus nyata; Batas keabsahan dan kegagalan model model relasional; Pertanyaan terbuka terkait model relasional. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang model relasional sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme model relasional langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian batas keabsahan uraian tentang model relasional. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil model relasional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme model relasional langkah demi langkah dalam batas keabsahan uraian tentang model relasional</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti model relasional sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (model relasional) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang model relasional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur model relasional diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi model relasional pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus model relasional dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada model relasional, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data model relasional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang model relasional dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang model relasional dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan model relasional pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, model relasional meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang model relasional. Ke depan, hasilnya diteruskan ke "Penerapan model relasional pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil model relasional sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada model relasional rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang model relasional. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ERD memetakan entitas sebelum dekomposisi relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan model relasional pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian batas keabsahan uraian tentang model relasional. Pada akhir subbab, pembaca sanggup membedakan model relasional dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang model relasional.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan model relasional pada kasus nyata dalam batas keabsahan uraian tentang model relasional</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: model relasional dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada model relasional bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal model relasional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang model relasional diambil kasus yang memuat model relasional, lalu model relasional dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data model relasional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga model relasional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang model relasional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme model relasional langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme model relasional langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang model relasional dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada model relasional, kekeliruan khas pembaca adalah tertukar antara model relasional dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian batas keabsahan uraian tentang model relasional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai model relasional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang model relasional</li>
    <li>Pokok kegagalan model model relasional pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: model relasional dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada model relasional bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal model relasional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang model relasional diambil kasus yang memuat model relasional, lalu model relasional dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data model relasional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga model relasional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang model relasional. Ruang subbab sebelumnya ("Penerapan model relasional pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan model relasional pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang model relasional dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian batas keabsahan uraian tentang model relasional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai model relasional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait model relasional dalam batas keabsahan uraian tentang model relasional</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti model relasional sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur model relasional diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi model relasional pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus model relasional dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada model relasional, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data model relasional yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang model relasional dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang model relasional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model model relasional") dan subbab berikutnya ("Sejarah singkat pemahaman tentang model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil model relasional sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian batas keabsahan uraian tentang model relasional. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil model relasional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang model relasional dalam batas keabsahan uraian tentang model relasional</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: model relasional dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada model relasional bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal model relasional dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang model relasional diambil kasus yang memuat model relasional, lalu model relasional dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data model relasional dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga model relasional harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang model relasional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait model relasional") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang model relasional dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian batas keabsahan uraian tentang model relasional. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil model relasional dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan model relasional dalam batas keabsahan uraian tentang model relasional</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah model relasional, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (model relasional) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang model relasional umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks model relasional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada model relasional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang model relasional yang memuat model relasional: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada model relasional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada model relasional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada model relasional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang model relasional. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang model relasional") dan subbab berikutnya ("Sintesis sementara mengenai model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai model relasional", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada model relasional ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan parsial pada kunci melanggar 2NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai model relasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan model relasional secara tepat dalam rangkaian batas keabsahan uraian tentang model relasional. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai model relasional — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai model relasional dalam batas keabsahan uraian tentang model relasional</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah model relasional, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — model relasional — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang model relasional, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks model relasional.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada model relasional, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang model relasional yang memuat model relasional: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada model relasional baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada model relasional diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada model relasional, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang model relasional dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan model relasional") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan model relasional" sebagai bekal masuk; tanpa bekal itu, model relasional kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang model relasional untuk dipakai pada bab berikutnya, "Keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui penerapan denormalisasi sekilas pada kasus nyata; Batas keabsahan dan kegagalan model denormalisasi sekilas; Salah tafsir yang lazim mengenai denormalisasi sekilas; Pertanyaan terbuka terkait denormalisasi sekilas. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan denormalisasi sekilas pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil denormalisasi sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan denormalisasi sekilas pada kasus nyata dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah denormalisasi sekilas, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — denormalisasi sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks denormalisasi sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada denormalisasi sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini yang memuat denormalisasi sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada denormalisasi sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada denormalisasi sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada denormalisasi sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, denormalisasi sekilas meletakkan bekal bagi seluruh rangkaian keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model denormalisasi sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada denormalisasi sekilas ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model denormalisasi sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok denormalisasi sekilas tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model denormalisasi sekilas pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah denormalisasi sekilas, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — denormalisasi sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks denormalisasi sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada denormalisasi sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini yang memuat denormalisasi sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada denormalisasi sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada denormalisasi sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada denormalisasi sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Penerapan denormalisasi sekilas pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan denormalisasi sekilas pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai denormalisasi sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai denormalisasi sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan denormalisasi sekilas dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai denormalisasi sekilas dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti denormalisasi sekilas sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — denormalisasi sekilas — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur denormalisasi sekilas diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi denormalisasi sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus denormalisasi sekilas dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada denormalisasi sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data denormalisasi sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang denormalisasi sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model denormalisasi sekilas") dan subbab berikutnya ("Pertanyaan terbuka terkait denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model denormalisasi sekilas" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait denormalisasi sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil denormalisasi sekilas sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada denormalisasi sekilas rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ERD memetakan entitas sebelum dekomposisi relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait denormalisasi sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil denormalisasi sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait denormalisasi sekilas dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: denormalisasi sekilas dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (denormalisasi sekilas) diurai lebih dulu, sebab kekeliruan pada keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada denormalisasi sekilas bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal denormalisasi sekilas dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini diambil kasus yang memuat denormalisasi sekilas, lalu denormalisasi sekilas dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data denormalisasi sekilas dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga denormalisasi sekilas harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai denormalisasi sekilas") dan subbab berikutnya ("Sejarah singkat pemahaman tentang denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai denormalisasi sekilas" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang denormalisasi sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang denormalisasi sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai denormalisasi sekilas — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang denormalisasi sekilas dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah denormalisasi sekilas, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — denormalisasi sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks denormalisasi sekilas.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada denormalisasi sekilas, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini yang memuat denormalisasi sekilas: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada denormalisasi sekilas baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada denormalisasi sekilas diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada denormalisasi sekilas, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait denormalisasi sekilas") dan subbab berikutnya ("Sintesis sementara mengenai denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait denormalisasi sekilas" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai denormalisasi sekilas", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai denormalisasi sekilas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan denormalisasi sekilas secara tepat dalam rangkaian keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil denormalisasi sekilas dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai denormalisasi sekilas dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti denormalisasi sekilas sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — denormalisasi sekilas — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur denormalisasi sekilas diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi denormalisasi sekilas pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus denormalisasi sekilas dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada denormalisasi sekilas, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data denormalisasi sekilas yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang denormalisasi sekilas dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang denormalisasi sekilas") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang denormalisasi sekilas" sebagai bekal masuk; tanpa bekal itu, denormalisasi sekilas kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan denormalisasi sekilas dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil denormalisasi sekilas sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Desain Database: Normalisasi hingga 3NF" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan parsial pada kunci melanggar 2NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Basis Data Relasional dan SQL. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: desain Database: Normalisasi hingga 3NF dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>
