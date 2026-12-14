<h1>DDL dan DML: CREATE, ALTER, INSERT</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> DDL (CREATE TABLE, ALTER, DROP; constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML (INSERT, UPDATE, DELETE); aplikasi (desain database, migrasi). TIDAK membahas SQL query (dibahas di Buku 01)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini; Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab berikutnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ke depan, hasilnya diteruskan ke "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian peta dan kedudukan bahasan buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme peta dan kedudukan bahasan buku ini langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok peta tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: DDL dan DML: CREATE, ALTER, INSERT untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang aplikasi (desain database, migrasi)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Batas keabsahan uraian tentang aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui bukti, data, dan contoh pendukung aplikasi (desain database, migrasi); Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi); Pertanyaan terbuka terkait aplikasi (desain database, migrasi); Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (desain database pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain database, migrasi) meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang aplikasi (desain database, migrasi). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok kegagalan model aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (desain database, migrasi) diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (desain database, migrasi) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (desain database dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain database dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang aplikasi (desain database, migrasi) diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang aplikasi (desain database, migrasi) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian batas keabsahan uraian tentang aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam batas keabsahan uraian tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang aplikasi (desain database, migrasi) untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada aplikasi (desain database, migrasi)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui penerapan aplikasi (desain database, migrasi) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi); Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi); Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Penerapan aplikasi (desain database, migrasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain database, migrasi) meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (desain database, migrasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (desain database, migrasi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (desain database, migrasi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BCNF memperketat syarat setiap determinan adalah kunci, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada besaran dan hubungan kunci pada aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada aplikasi (desain database, migrasi) diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada aplikasi (desain database, migrasi) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (desain database, migrasi), kekeliruan khas pembaca adalah tertukar antara aplikasi (desain database dan migrasi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain database tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain database tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada aplikasi (desain database, migrasi) untuk dipakai pada bab berikutnya, "Teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah; Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP; Batas keabsahan dan kegagalan model DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DDL (CREATE TABLE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DDL (CREATE TABLE, ALTER, DROP meletakkan bekal bagi seluruh rangkaian teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Ke depan, hasilnya diteruskan ke "Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DDL (CREATE TABLE dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DDL (CREATE TABLE, ALTER, DROP, kekeliruan khas pembaca adalah tertukar antara DDL (CREATE TABLE dan ALTER, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DDL (CREATE TABLE pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok kegagalan model DDL (CREATE TABLE pada subbab ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DDL (CREATE TABLE dalam teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP untuk dipakai pada bab berikutnya, "Keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait DDL (CREATE TABLE, ALTER, DROP dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah; Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP; Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP; Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DDL (CREATE TABLE dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DDL (CREATE TABLE, ALTER, DROP meletakkan bekal bagi seluruh rangkaian keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DDL (CREATE TABLE, ALTER, DROP ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DDL (CREATE TABLE pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DDL (CREATE TABLE dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DDL (CREATE TABLE, ALTER, DROP rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BCNF memperketat syarat setiap determinan adalah kunci, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DDL (CREATE TABLE dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan keterkaitan DDL (CREATE TABLE, ALTER, DROP dengan bahasan lain di buku ini dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah; Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata; Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme constraint: PK dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diambil kasus yang memuat constraint: PK, lalu constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data constraint: PK dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML meletakkan bekal bagi seluruh rangkaian mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, kekeliruan khas pembaca adalah tertukar antara constraint: PK dan UNIQUE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil constraint: PK dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung constraint: PK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diambil kasus yang memuat constraint: PK, lalu constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data constraint: PK dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah") dan subbab berikutnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok constraint: PK tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan constraint: PK dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diambil kasus yang memuat constraint: PK, lalu constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data constraint: PK dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, kekeliruan khas pembaca adalah tertukar antara constraint: PK dan UNIQUE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok constraint: PK tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok kegagalan model constraint: PK pada subbab ini</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil constraint: PK dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan constraint: PK dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah; Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok constraint: PK tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme constraint: PK dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diambil kasus yang memuat constraint: PK, lalu constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data constraint: PK dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, kekeliruan khas pembaca adalah tertukar antara constraint: PK dan UNIQUE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil constraint: PK dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung constraint: PK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (constraint: PK; UNIQUE; CHECK) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil constraint: PK dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok kegagalan model constraint: PK pada subbab ini</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diambil kasus yang memuat constraint: PK, lalu constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data constraint: PK dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai constraint: PK dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait constraint: PK dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan constraint: PK dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (constraint: PK; UNIQUE; CHECK) diurai lebih dulu, sebab kekeliruan pada sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML untuk dipakai pada bab berikutnya, "Model teoretis untuk DDL (CREATE TABLE, ALTER, DROP". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP; Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah; Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan model teoretis untuk DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DDL (CREATE TABLE, ALTER, DROP meletakkan bekal bagi seluruh rangkaian model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk DDL (CREATE TABLE, ALTER, DROP dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok hubungan dasar DDL (CREATE TABLE pada subbab ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk DDL (CREATE TABLE, ALTER, DROP dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DDL (CREATE TABLE, ALTER, DROP, kekeliruan khas pembaca adalah tertukar antara DDL (CREATE TABLE dan ALTER, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DDL (CREATE TABLE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DDL (CREATE TABLE dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP langkah demi langkah pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DDL (CREATE TABLE, ALTER, DROP ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kunci kandidat adalah calon kunci primer relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DDL (CREATE TABLE pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang model teoretis untuk DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") dan subbab berikutnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DDL (CREATE TABLE dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada model teoretis untuk DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DDL (CREATE TABLE, ALTER, DROP rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di model teoretis untuk DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini model teoretis untuk DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk DDL (CREATE TABLE, ALTER, DROP dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DDL (CREATE TABLE dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi model teoretis untuk DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam model teoretis untuk DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal model teoretis untuk DDL (CREATE TABLE, ALTER, DROP untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi (desain database, migrasi)". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan model teoretis untuk DDL (CREATE TABLE, ALTER, DROP dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (desain database, migrasi) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi); Penerapan aplikasi (desain database, migrasi) pada kasus nyata; Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (desain database, migrasi) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (desain database dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain database, migrasi) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok hubungan dasar aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (desain database, migrasi) diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Pengertian aplikasi (desain database, migrasi) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (desain database, migrasi) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (desain database, migrasi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (desain database, migrasi) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (desain database, migrasi), kekeliruan khas pembaca adalah tertukar antara aplikasi (desain database dan migrasi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (desain database, migrasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain database dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi salah tafsir yang lazim tentang aplikasi (desain database, migrasi) diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan salah tafsir yang lazim tentang aplikasi (desain database, migrasi) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (desain database, migrasi), kekeliruan khas pembaca adalah tertukar antara aplikasi (desain database dan migrasi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain database tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain database dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (desain database, migrasi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (desain database dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada salah tafsir yang lazim tentang aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (desain database, migrasi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain database tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain database dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi (desain database, migrasi) untuk dipakai pada bab berikutnya, "Pendalaman: aplikasi (desain database, migrasi)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pendalaman: aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme aplikasi (desain database, migrasi) langkah demi langkah; Penerapan aplikasi (desain database, migrasi) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi); Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (desain database, migrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian pendalaman: aplikasi (desain database, migrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain database — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain database, migrasi) meletakkan bekal bagi seluruh rangkaian pendalaman: aplikasi (desain database, migrasi). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (desain database, migrasi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (desain database, migrasi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: aplikasi (desain database, migrasi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (desain database, migrasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian pendalaman: aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (desain database, migrasi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (desain database, migrasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kunci kandidat adalah calon kunci primer relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian pendalaman: aplikasi (desain database, migrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain database — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok kegagalan model aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (desain database, migrasi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian pendalaman: aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (desain database, migrasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan parsial pada kunci melanggar 2NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian pendalaman: aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: aplikasi (desain database, migrasi) diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pendalaman: aplikasi (desain database, migrasi) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian pendalaman: aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada pendalaman: aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian pendalaman: aplikasi (desain database, migrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain database — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam pendalaman: aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: aplikasi (desain database, migrasi) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (desain database, migrasi); Mekanisme aplikasi (desain database, migrasi) langkah demi langkah; Penerapan aplikasi (desain database, migrasi) pada kasus nyata; Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain database tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok hubungan dasar aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain database, migrasi) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (desain database, migrasi) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (desain database, migrasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kunci kandidat adalah calon kunci primer relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (desain database, migrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain database — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain database dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)") dan subbab berikutnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (desain database, migrasi) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (desain database, migrasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kunci kandidat adalah calon kunci primer relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi (desain database, migrasi) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (desain database dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (desain database, migrasi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (desain database, migrasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain database — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok kegagalan model aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan aplikasi (desain database, migrasi) pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (desain database, migrasi) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain database — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (desain database dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (desain database, migrasi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain database dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) untuk dipakai pada bab berikutnya, "Constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada aplikasi (desain database, migrasi) dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah; Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Sejarah singkat pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme constraint: PK dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (constraint: PK; UNIQUE; CHECK) diurai lebih dulu, sebab kekeliruan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML meletakkan bekal bagi seluruh rangkaian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai constraint: PK — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung constraint: PK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai constraint: PK dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Sejarah singkat pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kunci kandidat adalah calon kunci primer relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai constraint: PK — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang constraint: PK dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil constraint: PK dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam constraint: PK dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok constraint: PK tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai constraint: PK dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (constraint: PK; UNIQUE; CHECK) diurai lebih dulu, sebab kekeliruan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML untuk dipakai pada bab berikutnya, "Mekanisme di balik DDL (CREATE TABLE, ALTER, DROP". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP; Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP; Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DDL (CREATE TABLE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DDL (CREATE TABLE, ALTER, DROP meletakkan bekal bagi seluruh rangkaian mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung DDL (CREATE TABLE pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DDL (CREATE TABLE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DDL (CREATE TABLE dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DDL (CREATE TABLE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DDL (CREATE TABLE dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik DDL (CREATE TABLE, ALTER, DROP untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DDL (CREATE TABLE, ALTER, DROP rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik DDL (CREATE TABLE, ALTER, DROP. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kunci kandidat adalah calon kunci primer relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata; Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP; Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DDL (CREATE TABLE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Ruang subbab berikutnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DDL (CREATE TABLE, ALTER, DROP meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Ke depan, hasilnya diteruskan ke "Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DDL (CREATE TABLE dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DDL (CREATE TABLE, ALTER, DROP ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DDL (CREATE TABLE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DDL (CREATE TABLE dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DDL (CREATE TABLE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar DDL (CREATE TABLE, ALTER, DROP untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP; Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah; Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DDL (CREATE TABLE, ALTER, DROP meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DDL (CREATE TABLE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok hubungan dasar DDL (CREATE TABLE pada subbab ini</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada DDL (CREATE TABLE, ALTER, DROP ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DDL (CREATE TABLE dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP langkah demi langkah pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DDL (CREATE TABLE, ALTER, DROP, kekeliruan khas pembaca adalah tertukar antara DDL (CREATE TABLE dan ALTER, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DDL (CREATE TABLE dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DDL (CREATE TABLE, ALTER, DROP, kekeliruan khas pembaca adalah tertukar antara DDL (CREATE TABLE dan ALTER, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DDL (CREATE TABLE dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada DDL (CREATE TABLE, ALTER, DROP untuk dipakai pada bab berikutnya, "Studi kasus: aplikasi (desain database, migrasi) pada sistem nyata". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme aplikasi (desain database, migrasi) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi); Pertanyaan terbuka terkait aplikasi (desain database, migrasi); Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: aplikasi (desain database, migrasi) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (desain database, migrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain database dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</li>
    <li>Pokok migrasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (desain database, migrasi) pada sistem nyata diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain database, migrasi) meletakkan bekal bagi seluruh rangkaian studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (desain database, migrasi) pada sistem nyata dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (desain database, migrasi), kekeliruan khas pembaca adalah tertukar antara aplikasi (desain database dan migrasi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain database tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (desain database pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (desain database, migrasi) pada sistem nyata diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ruang subbab sebelumnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (desain database, migrasi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (desain database, migrasi) pada sistem nyata dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain database tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (desain database dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: aplikasi (desain database, migrasi) pada sistem nyata yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (desain database dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada studi kasus: aplikasi (desain database, migrasi) pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: aplikasi (desain database, migrasi) pada sistem nyata diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: aplikasi (desain database, migrasi) pada sistem nyata dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (desain database, migrasi), kekeliruan khas pembaca adalah tertukar antara aplikasi (desain database dan migrasi), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain database tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: aplikasi (desain database, migrasi) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: aplikasi (desain database, migrasi) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: aplikasi (desain database, migrasi) pada sistem nyata untuk dipakai pada bab berikutnya, "Pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah; Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil constraint: PK dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian constraint: PK dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (constraint: PK; UNIQUE; CHECK) diurai lebih dulu, sebab kekeliruan pada pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diambil kasus yang memuat constraint: PK, lalu constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data constraint: PK dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML meletakkan bekal bagi seluruh rangkaian pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok constraint: PK tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok hubungan dasar constraint: PK pada subbab ini</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini") dan subbab berikutnya ("Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme constraint: PK dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (constraint: PK; UNIQUE; CHECK) diurai lebih dulu, sebab kekeliruan pada pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ERD memetakan entitas sebelum dekomposisi relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan constraint: PK dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait constraint: PK dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil constraint: PK dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam constraint: PK dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML untuk dipakai pada bab berikutnya, "Mekanisme di balik aplikasi (desain database, migrasi)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Mekanisme di balik aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (desain database, migrasi); Mekanisme aplikasi (desain database, migrasi) langkah demi langkah; Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi); Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian mekanisme di balik aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam mekanisme di balik aplikasi (desain database, migrasi)</li>
    <li>Pokok hubungan dasar aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain database, migrasi) meletakkan bekal bagi seluruh rangkaian mekanisme di balik aplikasi (desain database, migrasi). Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (desain database, migrasi) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (desain database, migrasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kunci kandidat adalah calon kunci primer relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (desain database, migrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian mekanisme di balik aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain database dalam mekanisme di balik aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (desain database, migrasi) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik aplikasi (desain database, migrasi). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kunci kandidat adalah calon kunci primer relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian mekanisme di balik aplikasi (desain database, migrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain database tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik aplikasi (desain database, migrasi)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (desain database pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (desain database, migrasi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian mekanisme di balik aplikasi (desain database, migrasi). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (desain database tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (desain database dalam mekanisme di balik aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian mekanisme di balik aplikasi (desain database, migrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain database — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam mekanisme di balik aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (aplikasi (desain database; migrasi)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik aplikasi (desain database, migrasi) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik aplikasi (desain database, migrasi) diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik aplikasi (desain database, migrasi) untuk dipakai pada bab berikutnya, "Teknik analisis terkait aplikasi (desain database, migrasi)". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik aplikasi (desain database, migrasi) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Teknik analisis terkait aplikasi (desain database, migrasi)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme aplikasi (desain database, migrasi) langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi); Pertanyaan terbuka terkait aplikasi (desain database, migrasi); Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait aplikasi (desain database, migrasi) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (desain database, migrasi) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (desain database, migrasi). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (desain database dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (desain database dalam teknik analisis terkait aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (desain database, migrasi). Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (desain database, migrasi) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait aplikasi (desain database, migrasi). Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (desain database, migrasi) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan parsial pada kunci melanggar 2NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (desain database, migrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain database — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait aplikasi (desain database, migrasi)</li>
    <li>Pokok kegagalan model aplikasi (desain database pada subbab ini</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Mekanisme aplikasi (desain database, migrasi) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (desain database, migrasi) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (desain database dalam teknik analisis terkait aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (desain database, migrasi) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (desain database, migrasi) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (desain database, migrasi) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (desain database dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada aplikasi (desain database, migrasi), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (desain database yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (desain database, migrasi) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (desain database, migrasi) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (desain database, migrasi). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (desain database — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (desain database dalam teknik analisis terkait aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (desain database, migrasi), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi (desain database; migrasi) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait aplikasi (desain database, migrasi). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (desain database, migrasi).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (desain database, migrasi), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait aplikasi (desain database, migrasi) yang memuat aplikasi (desain database: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi (desain database, migrasi) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (desain database diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (desain database, migrasi), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (desain database, migrasi)") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi (desain database, migrasi)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi (desain database, migrasi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (desain database, migrasi) secara tepat dalam rangkaian teknik analisis terkait aplikasi (desain database, migrasi). Pada akhir subbab, pembaca sanggup membedakan aplikasi (desain database dari migrasi) dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait aplikasi (desain database, migrasi).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi (desain database dalam teknik analisis terkait aplikasi (desain database, migrasi)</li>
    <li>Pokok migrasi) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (desain database, migrasi) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (desain database; migrasi) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait aplikasi (desain database, migrasi), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (desain database, migrasi) bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (desain database, migrasi) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait aplikasi (desain database, migrasi) diambil kasus yang memuat aplikasi (desain database, lalu aplikasi (desain database, migrasi) dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (desain database dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (desain database, migrasi) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait aplikasi (desain database, migrasi). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (desain database, migrasi)" sebagai bekal masuk; tanpa bekal itu, aplikasi (desain database, migrasi) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait aplikasi (desain database, migrasi) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait aplikasi (desain database, migrasi) dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini; Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata; Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (constraint: PK; UNIQUE; CHECK) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab berikutnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ke depan, hasilnya diteruskan ke "Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan parsial pada kunci melanggar 2NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok constraint: PK tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan transitif melanggar 3NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai constraint: PK — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai constraint: PK — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok constraint: PK tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai constraint: PK dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diambil kasus yang memuat constraint: PK, lalu constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data constraint: PK dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML untuk dipakai pada bab berikutnya, "Batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 21: Batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah; Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata; Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP; Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok DDL (CREATE TABLE tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DDL (CREATE TABLE, ALTER, DROP meletakkan bekal bagi seluruh rangkaian batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Ke depan, hasilnya diteruskan ke "Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DDL (CREATE TABLE, ALTER, DROP rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BCNF memperketat syarat setiap determinan adalah kunci, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme DDL (CREATE TABLE, ALTER, DROP langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DDL (CREATE TABLE, ALTER, DROP, kekeliruan khas pembaca adalah tertukar antara DDL (CREATE TABLE dan ALTER, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan DDL (CREATE TABLE, ALTER, DROP pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DDL (CREATE TABLE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti DDL (CREATE TABLE, ALTER, DROP sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (DDL (CREATE TABLE; ALTER; DROP) diurai lebih dulu, sebab kekeliruan pada batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur DDL (CREATE TABLE, ALTER, DROP diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi DDL (CREATE TABLE, ALTER, DROP pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus DDL (CREATE TABLE dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada DDL (CREATE TABLE, ALTER, DROP, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data DDL (CREATE TABLE yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang DDL (CREATE TABLE, ALTER, DROP dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil DDL (CREATE TABLE, ALTER, DROP sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada DDL (CREATE TABLE, ALTER, DROP rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan parsial pada kunci melanggar 2NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DDL (CREATE TABLE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai DDL (CREATE TABLE dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal batas keabsahan uraian tentang DDL (CREATE TABLE, ALTER, DROP untuk dipakai pada bab berikutnya, "Studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 22: Studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML; Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata; Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok constraint: PK tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian constraint: PK dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (constraint: PK; UNIQUE; CHECK) diurai lebih dulu, sebab kekeliruan pada studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML meletakkan bekal bagi seluruh rangkaian studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok constraint: PK tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok hubungan dasar constraint: PK pada subbab ini</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (constraint: PK; UNIQUE; CHECK) diurai lebih dulu, sebab kekeliruan pada studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata diambil kasus yang memuat constraint: PK, lalu constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data constraint: PK dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, kekeliruan khas pembaca adalah tertukar antara constraint: PK dan UNIQUE, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil constraint: PK dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan constraint: PK dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan parsial pada kunci melanggar 2NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai constraint: PK — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok kegagalan model constraint: PK pada subbab ini</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — constraint: PK; UNIQUE; CHECK — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus constraint: PK dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data constraint: PK yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Ruang subbab sebelumnya ("Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata") dan subbab berikutnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai constraint: PK — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai constraint: PK dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata yang memuat constraint: PK: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada constraint: PK diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok constraint: PK tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam constraint: PK dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata diambil kasus yang memuat constraint: PK, lalu constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data constraint: PK dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") dan subbab berikutnya ("Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML secara tepat dalam rangkaian studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Pada akhir subbab, pembaca sanggup membedakan constraint: PK dari UNIQUE dan memilih pendekatan yang tepat untuk masing-masing di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai constraint: PK dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata</li>
    <li>Pokok UNIQUE pada subbab ini</li>
    <li>Pokok CHECK pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — constraint: PK; UNIQUE; CHECK — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata diambil kasus yang memuat constraint: PK, lalu constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data constraint: PK dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML" sebagai bekal masuk; tanpa bekal itu, constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata untuk dipakai pada bab berikutnya, "Besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: constraint: PK, FK, UNIQUE, CHECK, NOT NULL, DEFAULT) dan DML pada sistem nyata dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 23: Besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP; Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP; Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian DDL (CREATE TABLE dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — DDL (CREATE TABLE; ALTER; DROP — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, DDL (CREATE TABLE, ALTER, DROP meletakkan bekal bagi seluruh rangkaian besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai DDL (CREATE TABLE dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian DDL (CREATE TABLE, ALTER, DROP dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada DDL (CREATE TABLE, ALTER, DROP, kekeliruan khas pembaca adalah tertukar antara DDL (CREATE TABLE dan ALTER, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Pada akhir subbab, pembaca sanggup membedakan DDL (CREATE TABLE dari ALTER dan memilih pendekatan yang tepat untuk masing-masing di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait DDL (CREATE TABLE dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: DDL (CREATE TABLE, ALTER, DROP dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada DDL (CREATE TABLE, ALTER, DROP bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal DDL (CREATE TABLE, ALTER, DROP dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP diambil kasus yang memuat DDL (CREATE TABLE, lalu DDL (CREATE TABLE, ALTER, DROP dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data DDL (CREATE TABLE dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga DDL (CREATE TABLE, ALTER, DROP harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai DDL (CREATE TABLE — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang DDL (CREATE TABLE dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE, ALTER, DROP</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan DDL (CREATE TABLE, ALTER, DROP secara tepat dalam rangkaian besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil DDL (CREATE TABLE dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam DDL (CREATE TABLE dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP</li>
    <li>Pokok ALTER pada subbab ini</li>
    <li>Pokok DROP pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah DDL (CREATE TABLE, ALTER, DROP, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — DDL (CREATE TABLE; ALTER; DROP — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks DDL (CREATE TABLE, ALTER, DROP.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP yang memuat DDL (CREATE TABLE: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada DDL (CREATE TABLE, ALTER, DROP baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada DDL (CREATE TABLE diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada DDL (CREATE TABLE, ALTER, DROP, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang DDL (CREATE TABLE, ALTER, DROP" sebagai bekal masuk; tanpa bekal itu, DDL (CREATE TABLE, ALTER, DROP kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal besaran dan hubungan kunci pada DDL (CREATE TABLE, ALTER, DROP untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 24: Sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "DDL dan DML: CREATE, ALTER, INSERT" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini; Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini; Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini; Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok hubungan dasar sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung sintesis pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang sintesis dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sintesis dan pertanyaan terbuka: DDL dan DML: CREATE, ALTER, INSERT dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Basis Data Relasional dan SQL. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

</details>
