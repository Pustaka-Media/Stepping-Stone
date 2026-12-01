<h1>SQL: SELECT, JOIN, dan Subquery</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, GROUP BY, HAVING, ORDER BY); aplikasi (analisis data, aplikasi database). TIDAK membahas DDL (dibahas di Buku 02)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi peta dan kedudukan bahasan buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus peta dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada peta dan kedudukan bahasan buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data peta yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang peta dan kedudukan bahasan buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ERD memetakan entitas sebelum dekomposisi relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada peta dan kedudukan bahasan buku ini, kekeliruan khas pembaca adalah tertukar antara peta dan kedudukan bahasan buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait peta dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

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
  <p>Di sini peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: SQL: SELECT, JOIN, dan Subquery untuk dipakai pada bab berikutnya, "SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SQL (SELECT dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery meletakkan bekal bagi seluruh rangkaian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok hubungan dasar SQL (SELECT pada subbab ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kunci kandidat adalah calon kunci primer relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SQL (SELECT pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SQL (SELECT dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, kekeliruan khas pembaca adalah tertukar antara SQL (SELECT dan WHERE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SQL (SELECT dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL (SELECT dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SQL (SELECT dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery untuk dipakai pada bab berikutnya, "Studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini; Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata; Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SQL (SELECT dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Ruang subbab berikutnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery meletakkan bekal bagi seluruh rangkaian studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Ke depan, hasilnya diteruskan ke "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SQL (SELECT dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Ruang subbab sebelumnya ("Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ERD memetakan entitas sebelum dekomposisi relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata</li>
    <li>Pokok kegagalan model SQL (SELECT pada subbab ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Ruang subbab sebelumnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SQL (SELECT dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL (SELECT dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SQL (SELECT dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada sistem nyata untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database); Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database); Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database); Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok hubungan dasar aplikasi (analisis data pada subbab ini</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (analisis data, aplikasi database) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (analisis data, aplikasi database) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (analisis data pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok kegagalan model aplikasi (analisis data pada subbab ini</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (analisis data dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (analisis data, aplikasi database), kekeliruan khas pembaca adalah tertukar antara aplikasi (analisis data dan aplikasi database), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (analisis data dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (analisis data dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi (analisis data, aplikasi database) untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SQL (SELECT dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok hubungan dasar SQL (SELECT pada subbab ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, kekeliruan khas pembaca adalah tertukar antara SQL (SELECT dan WHERE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok kegagalan model SQL (SELECT pada subbab ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SQL (SELECT dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, kekeliruan khas pembaca adalah tertukar antara SQL (SELECT dan WHERE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL (SELECT dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SQL (SELECT dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery untuk dipakai pada bab berikutnya, "Aplikasi (analisis data, aplikasi database)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Aplikasi (analisis data, aplikasi database)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database); Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database); Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi (analisis data, aplikasi database) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian aplikasi (analisis data, aplikasi database). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (analisis data — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (analisis data dalam aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (analisis data, aplikasi database) meletakkan bekal bagi seluruh rangkaian aplikasi (analisis data, aplikasi database). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok hubungan dasar aplikasi (analisis data pada subbab ini</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (analisis data, aplikasi database) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kunci kandidat adalah calon kunci primer relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian aplikasi (analisis data, aplikasi database). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (analisis data — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (analisis data pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (analisis data dalam aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (analisis data, aplikasi database) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi (analisis data, aplikasi database). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan parsial pada kunci melanggar 2NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian aplikasi (analisis data, aplikasi database). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (analisis data — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (analisis data dalam aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan aplikasi (analisis data, aplikasi database) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (analisis data, aplikasi database), kekeliruan khas pembaca adalah tertukar antara aplikasi (analisis data dan aplikasi database), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian aplikasi (analisis data, aplikasi database). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (analisis data — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (analisis data dalam aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (analisis data, aplikasi database) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi (analisis data, aplikasi database). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ERD memetakan entitas sebelum dekomposisi relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (analisis data dalam aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi (analisis data, aplikasi database) untuk dipakai pada bab berikutnya, "Keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah; Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SQL (SELECT dalam keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery meletakkan bekal bagi seluruh rangkaian keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SQL (SELECT dalam keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SQL (SELECT dalam keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, kekeliruan khas pembaca adalah tertukar antara SQL (SELECT dan WHERE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SQL (SELECT dalam keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SQL (SELECT dalam keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Teknik analisis terkait aplikasi (analisis data, aplikasi database)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Teknik analisis terkait aplikasi (analisis data, aplikasi database)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini; Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database); Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database); Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi (analisis data, aplikasi database) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian teknik analisis terkait aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (analisis data dalam teknik analisis terkait aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi (analisis data, aplikasi database). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (analisis data, aplikasi database) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait aplikasi (analisis data, aplikasi database). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi (analisis data, aplikasi database) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian teknik analisis terkait aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok kegagalan model aplikasi (analisis data pada subbab ini</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi (analisis data, aplikasi database) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian teknik analisis terkait aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (analisis data dalam teknik analisis terkait aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (analisis data, aplikasi database) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait aplikasi (analisis data, aplikasi database). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian teknik analisis terkait aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (analisis data dalam teknik analisis terkait aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi (analisis data, aplikasi database) dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian teknik analisis terkait aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (analisis data dalam teknik analisis terkait aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait aplikasi (analisis data, aplikasi database) untuk dipakai pada bab berikutnya, "Pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (analisis data, aplikasi database) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah; Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata; Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SQL (SELECT dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery meletakkan bekal bagi seluruh rangkaian pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, kekeliruan khas pembaca adalah tertukar antara SQL (SELECT dan WHERE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SQL (SELECT pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah") dan subbab berikutnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SQL (SELECT dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SQL (SELECT dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan parsial pada kunci melanggar 2NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL (SELECT dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SQL (SELECT dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SQL (SELECT dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery untuk dipakai pada bab berikutnya, "Bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata; Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok hubungan dasar SQL (SELECT pada subbab ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, kekeliruan khas pembaca adalah tertukar antara SQL (SELECT dan WHERE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SQL (SELECT pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SQL (SELECT dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan parsial pada kunci melanggar 2NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL (SELECT dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SQL (SELECT dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi (analisis data, aplikasi database)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Mekanisme di balik aplikasi (analisis data, aplikasi database)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database); Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database); Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi (analisis data, aplikasi database) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian mekanisme di balik aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (analisis data dalam mekanisme di balik aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (analisis data, aplikasi database). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (analisis data, aplikasi database) meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi (analisis data, aplikasi database). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (analisis data, aplikasi database) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian mekanisme di balik aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok hubungan dasar aplikasi (analisis data pada subbab ini</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (analisis data, aplikasi database) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian mekanisme di balik aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (analisis data pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (analisis data, aplikasi database) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian mekanisme di balik aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok kegagalan model aplikasi (analisis data pada subbab ini</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (analisis data, aplikasi database) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian mekanisme di balik aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (analisis data dalam mekanisme di balik aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian mekanisme di balik aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (analisis data dalam mekanisme di balik aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi (analisis data, aplikasi database) untuk dipakai pada bab berikutnya, "Model teoretis untuk aplikasi (analisis data, aplikasi database)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Model teoretis untuk aplikasi (analisis data, aplikasi database)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini; Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database); Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk aplikasi (analisis data, aplikasi database) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian model teoretis untuk aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (analisis data dalam model teoretis untuk aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (analisis data, aplikasi database). Ruang subbab berikutnya ("Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (analisis data, aplikasi database) meletakkan bekal bagi seluruh rangkaian model teoretis untuk aplikasi (analisis data, aplikasi database). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian model teoretis untuk aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (analisis data dalam model teoretis untuk aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (analisis data, aplikasi database) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi (analisis data, aplikasi database). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kunci kandidat adalah calon kunci primer relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian model teoretis untuk aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam model teoretis untuk aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok kegagalan model aplikasi (analisis data pada subbab ini</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam model teoretis untuk aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi (analisis data, aplikasi database) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian model teoretis untuk aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (analisis data dalam model teoretis untuk aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (analisis data, aplikasi database) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kunci kandidat adalah calon kunci primer relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian model teoretis untuk aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (analisis data dalam model teoretis untuk aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi (analisis data, aplikasi database) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian model teoretis untuk aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (analisis data dalam model teoretis untuk aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (analisis data, aplikasi database) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk aplikasi (analisis data, aplikasi database). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian model teoretis untuk aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (analisis data dalam model teoretis untuk aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk aplikasi (analisis data, aplikasi database) untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk aplikasi (analisis data, aplikasi database) dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini; Mekanisme aplikasi (analisis data, aplikasi database) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database); Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (analisis data dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Ruang subbab berikutnya ("Mekanisme aplikasi (analisis data, aplikasi database) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (analisis data, aplikasi database) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (analisis data, aplikasi database) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (analisis data, aplikasi database) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (analisis data dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata</li>
    <li>Pokok aplikasi database) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Ruang subbab sebelumnya ("Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (analisis data, aplikasi database), kekeliruan khas pembaca adalah tertukar antara aplikasi (analisis data dan aplikasi database), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (analisis data pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme aplikasi (analisis data, aplikasi database) langkah demi langkah") dan subbab berikutnya ("Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (analisis data, aplikasi database) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (analisis data dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata</li>
    <li>Pokok aplikasi database) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (analisis data, aplikasi database), kekeliruan khas pembaca adalah tertukar antara aplikasi (analisis data dan aplikasi database), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata</li>
    <li>Pokok kegagalan model aplikasi (analisis data pada subbab ini</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Ruang subbab sebelumnya ("Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (analisis data dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (analisis data, aplikasi database) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan parsial pada kunci melanggar 2NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (analisis data dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi (analisis data, aplikasi database) pada sistem nyata untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database); Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata; Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (analisis data dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (analisis data, aplikasi database) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (analisis data pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (analisis data dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (analisis data, aplikasi database) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (analisis data dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (analisis data dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (analisis data, aplikasi database), kekeliruan khas pembaca adalah tertukar antara aplikasi (analisis data dan aplikasi database), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (analisis data dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (analisis data dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi (analisis data; aplikasi database)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (analisis data dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi (analisis data, aplikasi database) untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah; Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok hubungan dasar SQL (SELECT pada subbab ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ke depan, hasilnya diteruskan ke "Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan parsial pada kunci melanggar 2NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme SQL (SELECT dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, kekeliruan khas pembaca adalah tertukar antara SQL (SELECT dan WHERE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL (SELECT dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SQL (SELECT dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SQL (SELECT dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BCNF memperketat syarat setiap determinan adalah kunci, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam SQL (SELECT dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery untuk dipakai pada bab berikutnya, "Teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata; Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung SQL (SELECT pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab berikutnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery meletakkan bekal bagi seluruh rangkaian teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ke depan, hasilnya diteruskan ke "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SQL (SELECT dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, kekeliruan khas pembaca adalah tertukar antara SQL (SELECT dan WHERE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL (SELECT dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SQL (SELECT dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SQL (SELECT dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kunci kandidat adalah calon kunci primer relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SQL (SELECT dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata; Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian SQL (SELECT dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok hubungan dasar SQL (SELECT pada subbab ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan SQL (SELECT dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, kekeliruan khas pembaca adalah tertukar antara SQL (SELECT dan WHERE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL (SELECT dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang SQL (SELECT dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SQL (SELECT dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery; Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok kegagalan model SQL (SELECT pada subbab ini</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai SQL (SELECT — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai SQL (SELECT dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery yang memuat SQL (SELECT: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada SQL (SELECT diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok SQL (SELECT tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait SQL (SELECT dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (SQL (SELECT; WHERE; JOIN: inner/left/right/full) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diambil kasus yang memuat SQL (SELECT, lalu SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data SQL (SELECT dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil SQL (SELECT dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan SQL (SELECT dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") dan subbab berikutnya ("Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery secara tepat dalam rangkaian batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Pada akhir subbab, pembaca sanggup membedakan SQL (SELECT dari WHERE dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai SQL (SELECT dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery</li>
    <li>Pokok WHERE pada subbab ini</li>
    <li>Pokok JOIN: inner/left/right/full pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — SQL (SELECT; WHERE; JOIN: inner/left/right/full — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus SQL (SELECT dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data SQL (SELECT yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery" sebagai bekal masuk; tanpa bekal itu, SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan aplikasi (analisis data, aplikasi database)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil SQL (SELECT, WHERE, JOIN: inner/left/right/full, subquery sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Contoh penerapan gagasan aplikasi (analisis data, aplikasi database)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database); Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan aplikasi (analisis data, aplikasi database) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (analisis data dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (analisis data, aplikasi database) meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (analisis data tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (analisis data pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (analisis data, aplikasi database) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (analisis data dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (analisis data, aplikasi database) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (analisis data — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok kegagalan model aplikasi (analisis data pada subbab ini</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (analisis data, aplikasi database) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi (analisis data, aplikasi database) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (analisis data dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (analisis data, aplikasi database) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Istilah penyusunnya — aplikasi (analisis data; aplikasi database) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (analisis data, aplikasi database) bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (analisis data, aplikasi database) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi contoh penerapan gagasan aplikasi (analisis data, aplikasi database) diambil kasus yang memuat aplikasi (analisis data, lalu aplikasi (analisis data, aplikasi database) dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (analisis data dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (analisis data, aplikasi database) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan contoh penerapan gagasan aplikasi (analisis data, aplikasi database) dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (analisis data, aplikasi database), kekeliruan khas pembaca adalah tertukar antara aplikasi (analisis data dan aplikasi database), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Pada akhir subbab, pembaca sanggup membedakan aplikasi (analisis data dari aplikasi database) dan memilih pendekatan yang tepat untuk masing-masing di dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (analisis data dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (analisis data, aplikasi database) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (analisis data, aplikasi database) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (analisis data, aplikasi database) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (analisis data dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada aplikasi (analisis data, aplikasi database), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (analisis data yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (analisis data, aplikasi database) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini contoh penerapan gagasan aplikasi (analisis data, aplikasi database) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (analisis data, aplikasi database) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi (analisis data, aplikasi database)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (analisis data, aplikasi database) secara tepat dalam rangkaian contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (analisis data — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (analisis data dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database)</li>
    <li>Pokok aplikasi database) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (analisis data, aplikasi database), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (analisis data; aplikasi database) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan aplikasi (analisis data, aplikasi database), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (analisis data, aplikasi database).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (analisis data, aplikasi database), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan aplikasi (analisis data, aplikasi database) yang memuat aplikasi (analisis data: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (analisis data, aplikasi database) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (analisis data diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (analisis data, aplikasi database), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan aplikasi (analisis data, aplikasi database). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (analisis data, aplikasi database)" sebagai bekal masuk; tanpa bekal itu, aplikasi (analisis data, aplikasi database) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan aplikasi (analisis data, aplikasi database) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "SQL: SELECT, JOIN, dan Subquery" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Ruang subbab berikutnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Ke depan, hasilnya diteruskan ke "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme sintesis dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok pertanyaan terbuka buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Di sini sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada sintesis dan pertanyaan terbuka buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Ruang subbab sebelumnya ("Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme sintesis dan pertanyaan terbuka buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai sintesis dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan transitif melanggar 3NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: SQL: SELECT, JOIN, dan Subquery. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Basis Data Relasional dan SQL. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
