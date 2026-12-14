<h1>Trigger, View, dan Stored Procedure</h1>

<h2>Daftar Bab Buku 06</h2>

<p><strong>Batas Cakupan:</strong> Trigger (BEFORE/AFTER); view (simple, materialized); stored procedure; function; aplikasi (aplikasi enterprise, audit log); aplikasi di industri (Oracle, PostgreSQL). TIDAK membahas DDL dasar (dibahas di Buku 02)</p>

<details>
<summary><h2>Bab 1: Peta dan kedudukan bahasan: trigger, View, dan Stored Procedure</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini; Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini; Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini; Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan peta dan kedudukan bahasan: trigger, View, dan Stored Procedure sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Pada akhir subbab, pembaca sanggup membedakan peta dari kedudukan bahasan buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure</li>
    <li>Pokok hubungan dasar peta pada subbab ini</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti peta dan kedudukan bahasan buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (peta; kedudukan bahasan buku ini) diurai lebih dulu, sebab kekeliruan pada peta dan kedudukan bahasan: trigger, View, dan Stored Procedure umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur peta dan kedudukan bahasan buku ini diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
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
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, peta dan kedudukan bahasan buku ini meletakkan bekal bagi seluruh rangkaian peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil peta dan kedudukan bahasan buku ini sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada peta dan kedudukan bahasan buku ini rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem kunci kandidat adalah calon kunci primer relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai peta — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung peta pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — peta; kedudukan bahasan buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di peta dan kedudukan bahasan: trigger, View, dan Stored Procedure, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: trigger, View, dan Stored Procedure yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai peta dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: trigger, View, dan Stored Procedure yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada peta dan kedudukan bahasan buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan transitif melanggar 3NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang peta dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah peta dan kedudukan bahasan buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks peta dan kedudukan bahasan buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada peta dan kedudukan bahasan buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang peta dan kedudukan bahasan: trigger, View, dan Stored Procedure yang memuat peta: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada peta dan kedudukan bahasan buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada peta diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada peta dan kedudukan bahasan buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini peta dan kedudukan bahasan: trigger, View, dan Stored Procedure dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini") dan subbab berikutnya ("Sintesis sementara mengenai peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai peta dan kedudukan bahasan buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai peta dan kedudukan bahasan buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan peta dan kedudukan bahasan buku ini secara tepat dalam rangkaian peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil peta dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai peta dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure</li>
    <li>Pokok kedudukan bahasan buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: peta dan kedudukan bahasan buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — peta; kedudukan bahasan buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada peta dan kedudukan bahasan buku ini bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal peta dan kedudukan bahasan buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi peta dan kedudukan bahasan: trigger, View, dan Stored Procedure diambil kasus yang memuat peta, lalu peta dan kedudukan bahasan buku ini dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data peta dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga peta dan kedudukan bahasan buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam peta dan kedudukan bahasan: trigger, View, dan Stored Procedure. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang peta dan kedudukan bahasan buku ini" sebagai bekal masuk; tanpa bekal itu, peta dan kedudukan bahasan buku ini kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal peta dan kedudukan bahasan: trigger, View, dan Stored Procedure untuk dipakai pada bab berikutnya, "Stored procedure". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan peta dan kedudukan bahasan: trigger, View, dan Stored Procedure dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Stored procedure</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar stored procedure; Penerapan stored procedure pada kasus nyata; Batas keabsahan dan kegagalan model stored procedure; Perbandingan dengan pendekatan lain dalam stored procedure. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan stored procedure sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar stored procedure</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian stored procedure. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai stored procedure — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam stored procedure</li>
    <li>Pokok hubungan dasar stored procedure pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti stored procedure sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — stored procedure — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di stored procedure, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur stored procedure diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi stored procedure pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus stored procedure dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada stored procedure, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data stored procedure yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang stored procedure dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini stored procedure dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan stored procedure pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, stored procedure meletakkan bekal bagi seluruh rangkaian stored procedure. Ke depan, hasilnya diteruskan ke "Penerapan stored procedure pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil stored procedure sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada stored procedure rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam stored procedure. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan parsial pada kunci melanggar 2NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan stored procedure pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian stored procedure. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stored procedure tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan stored procedure pada kasus nyata dalam stored procedure</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stored procedure, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (stored procedure) diurai lebih dulu, sebab kekeliruan pada stored procedure umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stored procedure.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stored procedure, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang stored procedure yang memuat stored procedure: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada stored procedure baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stored procedure diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stored procedure, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam stored procedure. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar stored procedure") dan subbab berikutnya ("Batas keabsahan dan kegagalan model stored procedure") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar stored procedure" sebagai bekal masuk; tanpa bekal itu, stored procedure kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model stored procedure", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stored procedure ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model stored procedure</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian stored procedure. Pada akhir subbab, pembaca sanggup membedakan stored procedure dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam stored procedure.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam stored procedure</li>
    <li>Pokok kegagalan model stored procedure pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stored procedure dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — stored procedure — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di stored procedure, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stored procedure bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stored procedure dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi stored procedure diambil kasus yang memuat stored procedure, lalu stored procedure dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stored procedure dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stored procedure harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam stored procedure. Ruang subbab sebelumnya ("Penerapan stored procedure pada kasus nyata") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam stored procedure") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan stored procedure pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, stored procedure kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam stored procedure", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan stored procedure dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan dengan pendekatan lain dalam stored procedure</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian stored procedure. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stored procedure tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam stored procedure dalam stored procedure</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: stored procedure dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (stored procedure) diurai lebih dulu, sebab kekeliruan pada stored procedure umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada stored procedure bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal stored procedure dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi stored procedure diambil kasus yang memuat stored procedure, lalu stored procedure dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data stored procedure dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga stored procedure harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam stored procedure. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model stored procedure") dan subbab berikutnya ("Sintesis sementara mengenai stored procedure") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model stored procedure" sebagai bekal masuk; tanpa bekal itu, stored procedure kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai stored procedure", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan stored procedure dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai stored procedure</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian stored procedure. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai stored procedure — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai stored procedure dalam stored procedure</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stored procedure, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — stored procedure — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di stored procedure, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stored procedure.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stored procedure, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang stored procedure yang memuat stored procedure: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada stored procedure baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stored procedure diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stored procedure, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini stored procedure dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam stored procedure") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam stored procedure" sebagai bekal masuk; tanpa bekal itu, stored procedure kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal stored procedure untuk dipakai pada bab berikutnya, "Mekanisme di balik function". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Mekanisme di balik function</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui bukti, data, dan contoh pendukung function; Penerapan function pada kasus nyata; Batas keabsahan dan kegagalan model function; Pertanyaan terbuka terkait function. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik function sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Bukti, data, dan contoh pendukung function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian mekanisme di balik function. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam mekanisme di balik function</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung function pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah function, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — function — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik function, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks function.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada function, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik function yang memuat function: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada function baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada function diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada function, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik function dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan function pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, function meletakkan bekal bagi seluruh rangkaian mekanisme di balik function. Ke depan, hasilnya diteruskan ke "Penerapan function pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan function pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian mekanisme di balik function. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan function pada kasus nyata dalam mekanisme di balik function</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: function dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Istilah penyusunnya — function — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik function. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada function bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal function dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik function diambil kasus yang memuat function, lalu function dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga function harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik function dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung function") dan subbab berikutnya ("Batas keabsahan dan kegagalan model function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik function dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada function, kekeliruan khas pembaca adalah tertukar antara function dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian mekanisme di balik function. Pada akhir subbab, pembaca sanggup membedakan function dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam mekanisme di balik function.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam mekanisme di balik function</li>
    <li>Pokok kegagalan model function pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: function dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — function — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik function. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada function bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal function dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik function diambil kasus yang memuat function, lalu function dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga function harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik function. Ruang subbab sebelumnya ("Penerapan function pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan function pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik function dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian mekanisme di balik function. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait function dalam mekanisme di balik function</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti function sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (function) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik function umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur function diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi function pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus function dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada function, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang function dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik function. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model function") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil function sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian mekanisme di balik function. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok function tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam function dalam mekanisme di balik function</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah function, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — function — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik function, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks function.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada function, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik function yang memuat function: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada function baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada function diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada function, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik function dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait function") dan subbab berikutnya ("Sintesis sementara mengenai function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian mekanisme di balik function. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok function tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai function dalam mekanisme di balik function</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah function, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (function) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik function umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks function.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada function, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik function yang memuat function: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada function baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada function diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada function, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik function dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik function untuk dipakai pada bab berikutnya, "Aplikasi (aplikasi enterprise, audit log)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Aplikasi (aplikasi enterprise, audit log)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme aplikasi (aplikasi enterprise, audit log) langkah demi langkah; Penerapan aplikasi (aplikasi enterprise, audit log) pada kasus nyata; Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log); Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi (aplikasi enterprise, audit log) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme aplikasi (aplikasi enterprise, audit log) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian aplikasi (aplikasi enterprise, audit log). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (aplikasi enterprise tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (aplikasi enterprise dalam aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok audit log) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (aplikasi enterprise, audit log) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi (aplikasi enterprise; audit log)) diurai lebih dulu, sebab kekeliruan pada aplikasi (aplikasi enterprise, audit log) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (aplikasi enterprise, audit log) diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (aplikasi enterprise, audit log) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (aplikasi enterprise dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada aplikasi (aplikasi enterprise, audit log), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (aplikasi enterprise yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (aplikasi enterprise, audit log) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi (aplikasi enterprise, audit log) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan aplikasi (aplikasi enterprise, audit log) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (aplikasi enterprise, audit log) meletakkan bekal bagi seluruh rangkaian aplikasi (aplikasi enterprise, audit log). Ke depan, hasilnya diteruskan ke "Penerapan aplikasi (aplikasi enterprise, audit log) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (aplikasi enterprise, audit log) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada aplikasi (aplikasi enterprise, audit log) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam aplikasi (aplikasi enterprise, audit log). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BCNF memperketat syarat setiap determinan adalah kunci, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan aplikasi (aplikasi enterprise, audit log) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian aplikasi (aplikasi enterprise, audit log). Pada akhir subbab, pembaca sanggup membedakan aplikasi (aplikasi enterprise dari audit log) dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi (aplikasi enterprise, audit log).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi (aplikasi enterprise dalam aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok audit log) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (aplikasi enterprise, audit log), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (aplikasi (aplikasi enterprise; audit log)) diurai lebih dulu, sebab kekeliruan pada aplikasi (aplikasi enterprise, audit log) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (aplikasi enterprise, audit log).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (aplikasi enterprise, audit log) yang memuat aplikasi (aplikasi enterprise: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada aplikasi (aplikasi enterprise, audit log) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (aplikasi enterprise diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi (aplikasi enterprise, audit log). Ruang subbab sebelumnya ("Mekanisme aplikasi (aplikasi enterprise, audit log) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (aplikasi enterprise, audit log) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (aplikasi enterprise, audit log) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan transitif melanggar 3NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian aplikasi (aplikasi enterprise, audit log). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (aplikasi enterprise — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (aplikasi enterprise dalam aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (aplikasi enterprise, audit log), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (aplikasi (aplikasi enterprise; audit log)) diurai lebih dulu, sebab kekeliruan pada aplikasi (aplikasi enterprise, audit log) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (aplikasi enterprise, audit log).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (aplikasi enterprise, audit log) yang memuat aplikasi (aplikasi enterprise: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada aplikasi (aplikasi enterprise, audit log) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (aplikasi enterprise diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi (aplikasi enterprise, audit log). Ruang subbab sebelumnya ("Penerapan aplikasi (aplikasi enterprise, audit log) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi (aplikasi enterprise, audit log) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian aplikasi (aplikasi enterprise, audit log). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (aplikasi enterprise — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise dalam aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (aplikasi enterprise, audit log) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — aplikasi (aplikasi enterprise; audit log) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi (aplikasi enterprise, audit log). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (aplikasi enterprise, audit log) diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (aplikasi enterprise, audit log) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (aplikasi enterprise dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada aplikasi (aplikasi enterprise, audit log), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (aplikasi enterprise yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (aplikasi enterprise, audit log) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi (aplikasi enterprise, audit log). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (aplikasi enterprise, audit log) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian aplikasi (aplikasi enterprise, audit log). Pada akhir subbab, pembaca sanggup membedakan aplikasi (aplikasi enterprise dari audit log) dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi (aplikasi enterprise, audit log).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise dalam aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (aplikasi enterprise, audit log), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (aplikasi enterprise; audit log) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di aplikasi (aplikasi enterprise, audit log), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (aplikasi enterprise, audit log).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi (aplikasi enterprise, audit log) yang memuat aplikasi (aplikasi enterprise: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada aplikasi (aplikasi enterprise, audit log) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (aplikasi enterprise diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam aplikasi (aplikasi enterprise, audit log). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi (aplikasi enterprise, audit log) untuk dipakai pada bab berikutnya, "Sejarah perkembangan pemahaman tentang function". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Sejarah perkembangan pemahaman tentang function</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar function; Mekanisme function langkah demi langkah; Pertanyaan terbuka terkait function; Teknik pengukuran yang terkait dengan function. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sejarah perkembangan pemahaman tentang function sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang function. Pada akhir subbab, pembaca sanggup membedakan function dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang function.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam sejarah perkembangan pemahaman tentang function</li>
    <li>Pokok hubungan dasar function pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti function sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — function — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang function. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur function diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi function pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus function dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada function, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang function dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang function. Ruang subbab berikutnya ("Mekanisme function langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, function meletakkan bekal bagi seluruh rangkaian sejarah perkembangan pemahaman tentang function. Ke depan, hasilnya diteruskan ke "Mekanisme function langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil function sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada function rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam sejarah perkembangan pemahaman tentang function. Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem BCNF memperketat syarat setiap determinan adalah kunci, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme function langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang function. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok function tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme function langkah demi langkah dalam sejarah perkembangan pemahaman tentang function</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: function dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — function — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sejarah perkembangan pemahaman tentang function. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada function bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal function dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang function diambil kasus yang memuat function, lalu function dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga function harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang function. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar function") dan subbab berikutnya ("Pertanyaan terbuka terkait function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang function dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada function, kekeliruan khas pembaca adalah tertukar antara function dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang function. Pada akhir subbab, pembaca sanggup membedakan function dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam sejarah perkembangan pemahaman tentang function.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait function dalam sejarah perkembangan pemahaman tentang function</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti function sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — function — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang function, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur function diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi function pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus function dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada function, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang function dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sejarah perkembangan pemahaman tentang function. Ruang subbab sebelumnya ("Mekanisme function langkah demi langkah") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme function langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil function sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang function. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai function — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan function dalam sejarah perkembangan pemahaman tentang function</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: function dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — function — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang function, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada function bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal function dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sejarah perkembangan pemahaman tentang function diambil kasus yang memuat function, lalu function dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga function harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini sejarah perkembangan pemahaman tentang function dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait function") dan subbab berikutnya ("Sintesis sementara mengenai function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sejarah perkembangan pemahaman tentang function dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada function, kekeliruan khas pembaca adalah tertukar antara function dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian sejarah perkembangan pemahaman tentang function. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai function — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai function dalam sejarah perkembangan pemahaman tentang function</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti function sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — function — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sejarah perkembangan pemahaman tentang function, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur function diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi function pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus function dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada function, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang function dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sejarah perkembangan pemahaman tentang function. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal sejarah perkembangan pemahaman tentang function untuk dipakai pada bab berikutnya, "Keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil function sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar aplikasi (aplikasi enterprise, audit log); Mekanisme aplikasi (aplikasi enterprise, audit log) langkah demi langkah; Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log); Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (aplikasi enterprise dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini</li>
    <li>Pokok hubungan dasar aplikasi (aplikasi enterprise pada subbab ini</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (aplikasi enterprise, audit log) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (aplikasi (aplikasi enterprise; audit log)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (aplikasi enterprise, audit log) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (aplikasi enterprise, audit log) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi (aplikasi enterprise, lalu aplikasi (aplikasi enterprise, audit log) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (aplikasi enterprise dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (aplikasi enterprise, audit log) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Ruang subbab berikutnya ("Mekanisme aplikasi (aplikasi enterprise, audit log) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (aplikasi enterprise, audit log) meletakkan bekal bagi seluruh rangkaian keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Ke depan, hasilnya diteruskan ke "Mekanisme aplikasi (aplikasi enterprise, audit log) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (aplikasi enterprise, audit log), kekeliruan khas pembaca adalah tertukar antara aplikasi (aplikasi enterprise dan audit log), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme aplikasi (aplikasi enterprise, audit log) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (aplikasi enterprise tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme aplikasi (aplikasi enterprise dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini</li>
    <li>Pokok audit log) langkah demi langkah pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (aplikasi enterprise, audit log) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (aplikasi (aplikasi enterprise; audit log)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (aplikasi enterprise, audit log) bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (aplikasi enterprise, audit log) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi (aplikasi enterprise, lalu aplikasi (aplikasi enterprise, audit log) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (aplikasi enterprise dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (aplikasi enterprise, audit log) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (aplikasi enterprise, audit log)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (aplikasi enterprise, audit log), kekeliruan khas pembaca adalah tertukar antara aplikasi (aplikasi enterprise dan audit log), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Pada akhir subbab, pembaca sanggup membedakan aplikasi (aplikasi enterprise dari audit log) dan memilih pendekatan yang tepat untuk masing-masing di dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini</li>
    <li>Pokok kegagalan model aplikasi (aplikasi enterprise pada subbab ini</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (aplikasi enterprise, audit log), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (aplikasi (aplikasi enterprise; audit log)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (aplikasi enterprise, audit log).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini yang memuat aplikasi (aplikasi enterprise: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada aplikasi (aplikasi enterprise, audit log) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (aplikasi enterprise diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme aplikasi (aplikasi enterprise, audit log) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme aplikasi (aplikasi enterprise, audit log) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (aplikasi enterprise dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (aplikasi enterprise, audit log) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (aplikasi enterprise; audit log) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (aplikasi enterprise, audit log) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (aplikasi enterprise, audit log) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi (aplikasi enterprise, lalu aplikasi (aplikasi enterprise, audit log) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (aplikasi enterprise dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (aplikasi enterprise, audit log) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log)") dan subbab berikutnya ("Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (aplikasi enterprise, audit log), kekeliruan khas pembaca adalah tertukar antara aplikasi (aplikasi enterprise dan audit log), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (aplikasi enterprise — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait aplikasi (aplikasi enterprise dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (aplikasi enterprise, audit log) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — aplikasi (aplikasi enterprise; audit log) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (aplikasi enterprise, audit log) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (aplikasi enterprise, audit log) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (aplikasi enterprise dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada aplikasi (aplikasi enterprise, audit log), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (aplikasi enterprise yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (aplikasi enterprise, audit log) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (aplikasi enterprise, audit log) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (aplikasi enterprise — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan aplikasi (aplikasi enterprise dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: aplikasi (aplikasi enterprise, audit log) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — aplikasi (aplikasi enterprise; audit log) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada aplikasi (aplikasi enterprise, audit log) bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal aplikasi (aplikasi enterprise, audit log) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini diambil kasus yang memuat aplikasi (aplikasi enterprise, lalu aplikasi (aplikasi enterprise, audit log) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data aplikasi (aplikasi enterprise dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga aplikasi (aplikasi enterprise, audit log) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada aplikasi (aplikasi enterprise, audit log), kekeliruan khas pembaca adalah tertukar antara aplikasi (aplikasi enterprise dan audit log), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (aplikasi enterprise — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (aplikasi enterprise, audit log) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi (aplikasi enterprise; audit log)) diurai lebih dulu, sebab kekeliruan pada keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (aplikasi enterprise, audit log) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (aplikasi enterprise, audit log) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (aplikasi enterprise dari awal sampai akhir: rumusan soal, penerapan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus pada aplikasi (aplikasi enterprise, audit log), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (aplikasi enterprise yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (aplikasi enterprise, audit log) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal keterkaitan aplikasi (aplikasi enterprise, audit log) dengan bahasan lain di buku ini untuk dipakai pada bab berikutnya, "Perbandingan pendekatan dalam memahami function". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (aplikasi enterprise, audit log) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Perbandingan pendekatan dalam memahami function</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme function langkah demi langkah; Bukti, data, dan contoh pendukung function; Batas keabsahan dan kegagalan model function; Pertanyaan terbuka terkait function. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan perbandingan pendekatan dalam memahami function sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme function langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian perbandingan pendekatan dalam memahami function. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme function langkah demi langkah dalam perbandingan pendekatan dalam memahami function</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: function dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (function) diurai lebih dulu, sebab kekeliruan pada perbandingan pendekatan dalam memahami function umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada function bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal function dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami function diambil kasus yang memuat function, lalu function dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga function harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami function. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, function meletakkan bekal bagi seluruh rangkaian perbandingan pendekatan dalam memahami function. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami function dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada function, kekeliruan khas pembaca adalah tertukar antara function dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian perbandingan pendekatan dalam memahami function. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil function dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam perbandingan pendekatan dalam memahami function</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung function pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: function dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — function — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami function. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada function bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal function dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami function diambil kasus yang memuat function, lalu function dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga function harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini perbandingan pendekatan dalam memahami function dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme function langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme function langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami function dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian perbandingan pendekatan dalam memahami function. Pada akhir subbab, pembaca sanggup membedakan function dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami function.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam perbandingan pendekatan dalam memahami function</li>
    <li>Pokok kegagalan model function pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: function dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Istilah penyusunnya — function — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami function. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada function bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal function dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami function diambil kasus yang memuat function, lalu function dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga function harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami function. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung function") dan subbab berikutnya ("Pertanyaan terbuka terkait function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami function dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian perbandingan pendekatan dalam memahami function. Pada akhir subbab, pembaca sanggup membedakan function dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami function.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait function dalam perbandingan pendekatan dalam memahami function</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti function sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — function — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami function, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur function diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi function pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus function dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada function, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang function dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami function. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model function") dan subbab berikutnya ("Sejarah singkat pemahaman tentang function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil function sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian perbandingan pendekatan dalam memahami function. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai function — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang function dalam perbandingan pendekatan dalam memahami function</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti function sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — function — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di perbandingan pendekatan dalam memahami function, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur function diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi function pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus function dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada function, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data function yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang function dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam perbandingan pendekatan dalam memahami function. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait function") dan subbab berikutnya ("Sintesis sementara mengenai function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai function", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil function sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai function</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan function secara tepat dalam rangkaian perbandingan pendekatan dalam memahami function. Pada akhir subbab, pembaca sanggup membedakan function dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam perbandingan pendekatan dalam memahami function.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai function dalam perbandingan pendekatan dalam memahami function</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: function dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — function — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam perbandingan pendekatan dalam memahami function. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada function bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal function dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi perbandingan pendekatan dalam memahami function diambil kasus yang memuat function, lalu function dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data function dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga function harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam perbandingan pendekatan dalam memahami function. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang function") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang function" sebagai bekal masuk; tanpa bekal itu, function kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal perbandingan pendekatan dalam memahami function untuk dipakai pada bab berikutnya, "Salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log)". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan perbandingan pendekatan dalam memahami function dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi (aplikasi enterprise, audit log) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar aplikasi (aplikasi enterprise, audit log); Bukti, data, dan contoh pendukung aplikasi (aplikasi enterprise, audit log); Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi (aplikasi enterprise, audit log) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (aplikasi enterprise dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi (aplikasi enterprise dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (aplikasi enterprise, audit log) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — aplikasi (aplikasi enterprise; audit log) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (aplikasi enterprise, audit log) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (aplikasi enterprise, audit log) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (aplikasi enterprise dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada aplikasi (aplikasi enterprise, audit log), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (aplikasi enterprise yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (aplikasi enterprise, audit log) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi (aplikasi enterprise, audit log) meletakkan bekal bagi seluruh rangkaian salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (aplikasi enterprise, audit log) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi (aplikasi enterprise — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok hubungan dasar aplikasi (aplikasi enterprise pada subbab ini</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (aplikasi enterprise, audit log), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (aplikasi enterprise; audit log) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (aplikasi enterprise, audit log).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) yang memuat aplikasi (aplikasi enterprise: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada aplikasi (aplikasi enterprise, audit log) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (aplikasi enterprise diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi (aplikasi enterprise, audit log) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi (aplikasi enterprise, audit log) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (aplikasi enterprise, audit log) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Pada akhir subbab, pembaca sanggup membedakan aplikasi (aplikasi enterprise dari audit log) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi (aplikasi enterprise pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (aplikasi enterprise, audit log), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Istilah penyusunnya — aplikasi (aplikasi enterprise; audit log) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (aplikasi enterprise, audit log).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) yang memuat aplikasi (aplikasi enterprise: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi (aplikasi enterprise, audit log) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (aplikasi enterprise diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar aplikasi (aplikasi enterprise, audit log)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi (aplikasi enterprise tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok kegagalan model aplikasi (aplikasi enterprise pada subbab ini</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (aplikasi enterprise, audit log), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi (aplikasi enterprise; audit log) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (aplikasi enterprise, audit log).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) yang memuat aplikasi (aplikasi enterprise: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada aplikasi (aplikasi enterprise, audit log) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (aplikasi enterprise diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi (aplikasi enterprise, audit log)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Pada akhir subbab, pembaca sanggup membedakan aplikasi (aplikasi enterprise dari audit log) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (aplikasi enterprise, audit log), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (aplikasi enterprise; audit log) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (aplikasi enterprise, audit log).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) yang memuat aplikasi (aplikasi enterprise: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan transitif melanggar 3NF diterapkan pada aplikasi (aplikasi enterprise, audit log) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (aplikasi enterprise diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi (aplikasi enterprise, audit log) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi (aplikasi enterprise dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi (aplikasi enterprise, audit log), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (aplikasi enterprise; audit log) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi (aplikasi enterprise, audit log).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) yang memuat aplikasi (aplikasi enterprise: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada aplikasi (aplikasi enterprise, audit log) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi (aplikasi enterprise diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi (aplikasi enterprise, audit log), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise, audit log)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise, audit log)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi (aplikasi enterprise, audit log) secara tepat dalam rangkaian salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log). Pada akhir subbab, pembaca sanggup membedakan aplikasi (aplikasi enterprise dari audit log) dan memilih pendekatan yang tepat untuk masing-masing di dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam aplikasi (aplikasi enterprise dalam salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log)</li>
    <li>Pokok audit log) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti aplikasi (aplikasi enterprise, audit log) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — aplikasi (aplikasi enterprise; audit log) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur aplikasi (aplikasi enterprise, audit log) diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi aplikasi (aplikasi enterprise, audit log) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus aplikasi (aplikasi enterprise dari awal sampai akhir: rumusan soal, penerapan pakem BCNF memperketat syarat setiap determinan adalah kunci pada aplikasi (aplikasi enterprise, audit log), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data aplikasi (aplikasi enterprise yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang aplikasi (aplikasi enterprise, audit log) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang aplikasi (aplikasi enterprise, audit log)" sebagai bekal masuk; tanpa bekal itu, aplikasi (aplikasi enterprise, audit log) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal salah tafsir yang lazim tentang aplikasi (aplikasi enterprise, audit log) untuk dipakai pada bab berikutnya, "Mekanisme di balik trigger (BEFORE/AFTER)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil aplikasi (aplikasi enterprise, audit log) sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Mekanisme di balik trigger (BEFORE/AFTER)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini; Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER); Pertanyaan terbuka terkait trigger (BEFORE/AFTER); Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan mekanisme di balik trigger (BEFORE/AFTER) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian mekanisme di balik trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian trigger (BEFORE/AFTER) dalam mekanisme di balik trigger (BEFORE/AFTER)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik trigger (BEFORE/AFTER). Ruang subbab berikutnya ("Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, trigger (BEFORE/AFTER) meletakkan bekal bagi seluruh rangkaian mekanisme di balik trigger (BEFORE/AFTER). Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik trigger (BEFORE/AFTER) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian mekanisme di balik trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai trigger (BEFORE/AFTER) dalam mekanisme di balik trigger (BEFORE/AFTER)</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti trigger (BEFORE/AFTER) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — trigger (BEFORE/AFTER) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik trigger (BEFORE/AFTER), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur trigger (BEFORE/AFTER) diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi trigger (BEFORE/AFTER) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus trigger (BEFORE/AFTER) dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada trigger (BEFORE/AFTER), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data trigger (BEFORE/AFTER) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang trigger (BEFORE/AFTER) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Pertanyaan terbuka terkait trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil trigger (BEFORE/AFTER) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada trigger (BEFORE/AFTER) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam mekanisme di balik trigger (BEFORE/AFTER). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan parsial pada kunci melanggar 2NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian mekanisme di balik trigger (BEFORE/AFTER). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil trigger (BEFORE/AFTER) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait trigger (BEFORE/AFTER) dalam mekanisme di balik trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — trigger (BEFORE/AFTER) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di mekanisme di balik trigger (BEFORE/AFTER), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi mekanisme di balik trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam mekanisme di balik trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan mekanisme di balik trigger (BEFORE/AFTER) dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian mekanisme di balik trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang trigger (BEFORE/AFTER) dalam mekanisme di balik trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti trigger (BEFORE/AFTER) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada mekanisme di balik trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur trigger (BEFORE/AFTER) diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi trigger (BEFORE/AFTER) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus trigger (BEFORE/AFTER) dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada trigger (BEFORE/AFTER), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data trigger (BEFORE/AFTER) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang trigger (BEFORE/AFTER) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini mekanisme di balik trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait trigger (BEFORE/AFTER)") dan subbab berikutnya ("Sintesis sementara mengenai trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil trigger (BEFORE/AFTER) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian mekanisme di balik trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai trigger (BEFORE/AFTER) dalam mekanisme di balik trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam mekanisme di balik trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang mekanisme di balik trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam mekanisme di balik trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal mekanisme di balik trigger (BEFORE/AFTER) untuk dipakai pada bab berikutnya, "Pendalaman: trigger (BEFORE/AFTER)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Pendalaman: trigger (BEFORE/AFTER)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini; Mekanisme trigger (BEFORE/AFTER) langkah demi langkah; Penerapan trigger (BEFORE/AFTER) pada kasus nyata; Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pendalaman: trigger (BEFORE/AFTER) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pendalaman: trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian trigger (BEFORE/AFTER) dalam pendalaman: trigger (BEFORE/AFTER)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti trigger (BEFORE/AFTER) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur trigger (BEFORE/AFTER) diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi trigger (BEFORE/AFTER) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus trigger (BEFORE/AFTER) dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada trigger (BEFORE/AFTER), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data trigger (BEFORE/AFTER) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang trigger (BEFORE/AFTER) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: trigger (BEFORE/AFTER). Ruang subbab berikutnya ("Mekanisme trigger (BEFORE/AFTER) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, trigger (BEFORE/AFTER) meletakkan bekal bagi seluruh rangkaian pendalaman: trigger (BEFORE/AFTER). Ke depan, hasilnya diteruskan ke "Mekanisme trigger (BEFORE/AFTER) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem kunci kandidat adalah calon kunci primer relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil trigger (BEFORE/AFTER) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme trigger (BEFORE/AFTER) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pendalaman: trigger (BEFORE/AFTER). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil trigger (BEFORE/AFTER) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme trigger (BEFORE/AFTER) langkah demi langkah dalam pendalaman: trigger (BEFORE/AFTER)</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — trigger (BEFORE/AFTER) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: trigger (BEFORE/AFTER), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan trigger (BEFORE/AFTER) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan trigger (BEFORE/AFTER) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pendalaman: trigger (BEFORE/AFTER) dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada trigger (BEFORE/AFTER), kekeliruan khas pembaca adalah tertukar antara trigger (BEFORE/AFTER) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan trigger (BEFORE/AFTER) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pendalaman: trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan trigger (BEFORE/AFTER) pada kasus nyata dalam pendalaman: trigger (BEFORE/AFTER)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada pendalaman: trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme trigger (BEFORE/AFTER) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme trigger (BEFORE/AFTER) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada trigger (BEFORE/AFTER) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan parsial pada kunci melanggar 2NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pendalaman: trigger (BEFORE/AFTER). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil trigger (BEFORE/AFTER) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai trigger (BEFORE/AFTER) dalam pendalaman: trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada pendalaman: trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan trigger (BEFORE/AFTER) pada kasus nyata") dan subbab berikutnya ("Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan trigger (BEFORE/AFTER) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada trigger (BEFORE/AFTER) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pendalaman: trigger (BEFORE/AFTER). Pada akhir subbab, pembaca sanggup membedakan trigger (BEFORE/AFTER) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam pendalaman: trigger (BEFORE/AFTER).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang trigger (BEFORE/AFTER) dalam pendalaman: trigger (BEFORE/AFTER)</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — trigger (BEFORE/AFTER) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pendalaman: trigger (BEFORE/AFTER), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pendalaman: trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pendalaman: trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pendalaman: trigger (BEFORE/AFTER) dengan pakem kunci kandidat adalah calon kunci primer relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pendalaman: trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan trigger (BEFORE/AFTER) dalam pendalaman: trigger (BEFORE/AFTER)</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti trigger (BEFORE/AFTER) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur trigger (BEFORE/AFTER) diringkas oleh pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi trigger (BEFORE/AFTER) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus trigger (BEFORE/AFTER) dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada trigger (BEFORE/AFTER), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data trigger (BEFORE/AFTER) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang trigger (BEFORE/AFTER) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pendalaman: trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)") dan subbab berikutnya ("Sintesis sementara mengenai trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil trigger (BEFORE/AFTER) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada trigger (BEFORE/AFTER) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam pendalaman: trigger (BEFORE/AFTER). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ketergantungan parsial pada kunci melanggar 2NF, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pendalaman: trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai trigger (BEFORE/AFTER) dalam pendalaman: trigger (BEFORE/AFTER)</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pendalaman: trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pendalaman: trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pendalaman: trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pendalaman: trigger (BEFORE/AFTER) untuk dipakai pada bab berikutnya, "Teknik analisis terkait trigger (BEFORE/AFTER)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Teknik analisis terkait trigger (BEFORE/AFTER)</h2></summary>

<p><em>Konteks bab:</em> Ruang lingkup bab ini adalah bagian dari buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme trigger (BEFORE/AFTER) langkah demi langkah; Penerapan trigger (BEFORE/AFTER) pada kasus nyata; Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER); Pertanyaan terbuka terkait trigger (BEFORE/AFTER). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan teknik analisis terkait trigger (BEFORE/AFTER) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme trigger (BEFORE/AFTER) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian teknik analisis terkait trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme trigger (BEFORE/AFTER) langkah demi langkah dalam teknik analisis terkait trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Penerapan trigger (BEFORE/AFTER) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, trigger (BEFORE/AFTER) meletakkan bekal bagi seluruh rangkaian teknik analisis terkait trigger (BEFORE/AFTER). Ke depan, hasilnya diteruskan ke "Penerapan trigger (BEFORE/AFTER) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait trigger (BEFORE/AFTER) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada trigger (BEFORE/AFTER), kekeliruan khas pembaca adalah tertukar antara trigger (BEFORE/AFTER) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan trigger (BEFORE/AFTER) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian teknik analisis terkait trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan trigger (BEFORE/AFTER) pada kasus nyata dalam teknik analisis terkait trigger (BEFORE/AFTER)</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme trigger (BEFORE/AFTER) langkah demi langkah") dan subbab berikutnya ("Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme trigger (BEFORE/AFTER) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada trigger (BEFORE/AFTER) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ERD memetakan entitas sebelum dekomposisi relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian teknik analisis terkait trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam teknik analisis terkait trigger (BEFORE/AFTER)</li>
    <li>Pokok kegagalan model trigger (BEFORE/AFTER) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: ketergantungan transitif melanggar 3NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini teknik analisis terkait trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Penerapan trigger (BEFORE/AFTER) pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan trigger (BEFORE/AFTER) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait trigger (BEFORE/AFTER) dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian teknik analisis terkait trigger (BEFORE/AFTER). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil trigger (BEFORE/AFTER) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait trigger (BEFORE/AFTER) dalam teknik analisis terkait trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Pembaca dikenalkan pada kosakata pokoknya — trigger (BEFORE/AFTER) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di teknik analisis terkait trigger (BEFORE/AFTER), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi teknik analisis terkait trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam teknik analisis terkait trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan teknik analisis terkait trigger (BEFORE/AFTER) dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian teknik analisis terkait trigger (BEFORE/AFTER). Pada akhir subbab, pembaca sanggup membedakan trigger (BEFORE/AFTER) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam teknik analisis terkait trigger (BEFORE/AFTER).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang trigger (BEFORE/AFTER) dalam teknik analisis terkait trigger (BEFORE/AFTER)</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam teknik analisis terkait trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang teknik analisis terkait trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait trigger (BEFORE/AFTER)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Teknik pengukuran yang terkait dengan trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian teknik analisis terkait trigger (BEFORE/AFTER). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil trigger (BEFORE/AFTER) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan trigger (BEFORE/AFTER) dalam teknik analisis terkait trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti trigger (BEFORE/AFTER) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada teknik analisis terkait trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur trigger (BEFORE/AFTER) diringkas oleh pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi trigger (BEFORE/AFTER) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus trigger (BEFORE/AFTER) dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada trigger (BEFORE/AFTER), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data trigger (BEFORE/AFTER) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang trigger (BEFORE/AFTER) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam teknik analisis terkait trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal teknik analisis terkait trigger (BEFORE/AFTER) untuk dipakai pada bab berikutnya, "Studi kasus: view (simple, materialized) pada sistem nyata". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem BCNF memperketat syarat setiap determinan adalah kunci; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil trigger (BEFORE/AFTER) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada trigger (BEFORE/AFTER) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam teknik analisis terkait trigger (BEFORE/AFTER). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Studi kasus: view (simple, materialized) pada sistem nyata</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar view (simple, materialized); Batas keabsahan dan kegagalan model view (simple, materialized); Pertanyaan terbuka terkait view (simple, materialized); Teknik pengukuran yang terkait dengan view (simple, materialized). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan studi kasus: view (simple, materialized) pada sistem nyata sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar view (simple, materialized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan view (simple, materialized) secara tepat dalam rangkaian studi kasus: view (simple, materialized) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok view (simple tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam studi kasus: view (simple, materialized) pada sistem nyata</li>
    <li>Pokok hubungan dasar view (simple pada subbab ini</li>
    <li>Pokok materialized) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: view (simple, materialized) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — view (simple; materialized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: view (simple, materialized) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada view (simple, materialized) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal view (simple, materialized) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: view (simple, materialized) pada sistem nyata diambil kasus yang memuat view (simple, lalu view (simple, materialized) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data view (simple dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga view (simple, materialized) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: view (simple, materialized) pada sistem nyata. Ruang subbab berikutnya ("Batas keabsahan dan kegagalan model view (simple, materialized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, view (simple, materialized) meletakkan bekal bagi seluruh rangkaian studi kasus: view (simple, materialized) pada sistem nyata. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model view (simple, materialized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: view (simple, materialized) pada sistem nyata dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada view (simple, materialized), kekeliruan khas pembaca adalah tertukar antara view (simple dan materialized), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Batas keabsahan dan kegagalan model view (simple, materialized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan view (simple, materialized) secara tepat dalam rangkaian studi kasus: view (simple, materialized) pada sistem nyata. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok view (simple tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam studi kasus: view (simple, materialized) pada sistem nyata</li>
    <li>Pokok kegagalan model view (simple pada subbab ini</li>
    <li>Pokok materialized) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah view (simple, materialized), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — view (simple; materialized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: view (simple, materialized) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks view (simple, materialized).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada view (simple, materialized), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang studi kasus: view (simple, materialized) pada sistem nyata yang memuat view (simple: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada view (simple, materialized) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada view (simple diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada view (simple, materialized), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam studi kasus: view (simple, materialized) pada sistem nyata. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar view (simple, materialized)") dan subbab berikutnya ("Pertanyaan terbuka terkait view (simple, materialized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar view (simple, materialized)" sebagai bekal masuk; tanpa bekal itu, view (simple, materialized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait view (simple, materialized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Pertanyaan terbuka terkait view (simple, materialized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan view (simple, materialized) secara tepat dalam rangkaian studi kasus: view (simple, materialized) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil view (simple dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait view (simple dalam studi kasus: view (simple, materialized) pada sistem nyata</li>
    <li>Pokok materialized) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti view (simple, materialized) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — view (simple; materialized) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di studi kasus: view (simple, materialized) pada sistem nyata, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur view (simple, materialized) diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi view (simple, materialized) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus view (simple dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada view (simple, materialized), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data view (simple yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang view (simple, materialized) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: view (simple, materialized) pada sistem nyata. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model view (simple, materialized)") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan view (simple, materialized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model view (simple, materialized)" sebagai bekal masuk; tanpa bekal itu, view (simple, materialized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan view (simple, materialized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil view (simple, materialized) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>D. Teknik pengukuran yang terkait dengan view (simple, materialized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan view (simple, materialized) secara tepat dalam rangkaian studi kasus: view (simple, materialized) pada sistem nyata. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai view (simple — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan view (simple dalam studi kasus: view (simple, materialized) pada sistem nyata</li>
    <li>Pokok materialized) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: view (simple, materialized) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — view (simple; materialized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: view (simple, materialized) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada view (simple, materialized) bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal view (simple, materialized) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: view (simple, materialized) pada sistem nyata diambil kasus yang memuat view (simple, lalu view (simple, materialized) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data view (simple dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga view (simple, materialized) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: view (simple, materialized) pada sistem nyata. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait view (simple, materialized)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam view (simple, materialized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait view (simple, materialized)" sebagai bekal masuk; tanpa bekal itu, view (simple, materialized) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam view (simple, materialized)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: view (simple, materialized) pada sistem nyata dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada view (simple, materialized), kekeliruan khas pembaca adalah tertukar antara view (simple dan materialized), serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan dengan pendekatan lain dalam view (simple, materialized)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan view (simple, materialized) secara tepat dalam rangkaian studi kasus: view (simple, materialized) pada sistem nyata. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil view (simple dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam view (simple dalam studi kasus: view (simple, materialized) pada sistem nyata</li>
    <li>Pokok materialized) pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: view (simple, materialized) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan transitif melanggar 3NF. Istilah penyusunnya — view (simple; materialized) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam studi kasus: view (simple, materialized) pada sistem nyata. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada view (simple, materialized) bertumpu pada pakem kelompok ini: BCNF memperketat syarat setiap determinan adalah kunci. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal view (simple, materialized) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi studi kasus: view (simple, materialized) pada sistem nyata diambil kasus yang memuat view (simple, lalu view (simple, materialized) dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data view (simple dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga view (simple, materialized) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam studi kasus: view (simple, materialized) pada sistem nyata. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan view (simple, materialized)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan view (simple, materialized)" sebagai bekal masuk; tanpa bekal itu, view (simple, materialized) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal studi kasus: view (simple, materialized) pada sistem nyata untuk dipakai pada bab berikutnya, "Pertanyaan terbuka seputar trigger (BEFORE/AFTER)". Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan studi kasus: view (simple, materialized) pada sistem nyata dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pertanyaan terbuka seputar trigger (BEFORE/AFTER)</h2></summary>

<p><em>Konteks bab:</em> Di dalam susunan buku, bab ini termasuk kelompok bahasan buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini; Besaran penentu dan hubungan dasar trigger (BEFORE/AFTER); Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER); Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan pertanyaan terbuka seputar trigger (BEFORE/AFTER) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pertanyaan terbuka seputar trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian trigger (BEFORE/AFTER) dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti trigger (BEFORE/AFTER) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur trigger (BEFORE/AFTER) diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi trigger (BEFORE/AFTER) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus trigger (BEFORE/AFTER) dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada trigger (BEFORE/AFTER), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data trigger (BEFORE/AFTER) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang trigger (BEFORE/AFTER) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Besaran penentu dan hubungan dasar trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, trigger (BEFORE/AFTER) meletakkan bekal bagi seluruh rangkaian pertanyaan terbuka seputar trigger (BEFORE/AFTER). Ke depan, hasilnya diteruskan ke "Besaran penentu dan hubungan dasar trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil trigger (BEFORE/AFTER) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>B. Besaran penentu dan hubungan dasar trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pertanyaan terbuka seputar trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER)</li>
    <li>Pokok hubungan dasar trigger (BEFORE/AFTER) pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: bagian pembentuknya beserta hubungan antarunsur</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Pembaca dikenalkan pada kosakata pokoknya — trigger (BEFORE/AFTER) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar trigger (BEFORE/AFTER), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada trigger (BEFORE/AFTER) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan parsial pada kunci melanggar 2NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pertanyaan terbuka seputar trigger (BEFORE/AFTER). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil trigger (BEFORE/AFTER) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung trigger (BEFORE/AFTER) pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — trigger (BEFORE/AFTER) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di pertanyaan terbuka seputar trigger (BEFORE/AFTER), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: kunci kandidat adalah calon kunci primer relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem normalisasi meniadakan anomali sisip, ubah, dan hapus sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar trigger (BEFORE/AFTER)") dan subbab berikutnya ("Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar trigger (BEFORE/AFTER) dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pertanyaan terbuka seputar trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER)</li>
    <li>Pokok kegagalan model trigger (BEFORE/AFTER) pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti trigger (BEFORE/AFTER) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur trigger (BEFORE/AFTER) diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi trigger (BEFORE/AFTER) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus trigger (BEFORE/AFTER) dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan parsial pada kunci melanggar 2NF pada trigger (BEFORE/AFTER), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data trigger (BEFORE/AFTER) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang trigger (BEFORE/AFTER) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini pertanyaan terbuka seputar trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER)") dan subbab berikutnya ("Pertanyaan terbuka terkait trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil trigger (BEFORE/AFTER) sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pertanyaan terbuka terkait trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pertanyaan terbuka seputar trigger (BEFORE/AFTER). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil trigger (BEFORE/AFTER) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait trigger (BEFORE/AFTER) dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER)") dan subbab berikutnya ("Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>F. Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pertanyaan terbuka seputar trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang trigger (BEFORE/AFTER) dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — BCNF memperketat syarat setiap determinan adalah kunci. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi pertanyaan terbuka seputar trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem kunci kandidat adalah calon kunci primer relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait trigger (BEFORE/AFTER)") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan pertanyaan terbuka seputar trigger (BEFORE/AFTER) dengan pakem ERD memetakan entitas sebelum dekomposisi relasi; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>G. Perbandingan dengan pendekatan lain dalam trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian pertanyaan terbuka seputar trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam trigger (BEFORE/AFTER) dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada pertanyaan terbuka seputar trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang pertanyaan terbuka seputar trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam pertanyaan terbuka seputar trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal pertanyaan terbuka seputar trigger (BEFORE/AFTER) untuk dipakai pada bab berikutnya, "Contoh penerapan gagasan stored procedure". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Contoh penerapan gagasan stored procedure</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui besaran penentu dan hubungan dasar stored procedure; Mekanisme stored procedure langkah demi langkah; Penerapan stored procedure pada kasus nyata; Sejarah singkat pemahaman tentang stored procedure. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan contoh penerapan gagasan stored procedure sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Besaran penentu dan hubungan dasar stored procedure</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian contoh penerapan gagasan stored procedure. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stored procedure tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok besaran penentu dalam contoh penerapan gagasan stored procedure</li>
    <li>Pokok hubungan dasar stored procedure pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stored procedure, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Istilah penyusunnya — stored procedure — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan stored procedure. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stored procedure.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stored procedure, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan stored procedure yang memuat stored procedure: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada stored procedure baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stored procedure diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stored procedure, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan stored procedure. Ruang subbab berikutnya ("Mekanisme stored procedure langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, stored procedure meletakkan bekal bagi seluruh rangkaian contoh penerapan gagasan stored procedure. Ke depan, hasilnya diteruskan ke "Mekanisme stored procedure langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stored procedure ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan parsial pada kunci melanggar 2NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme stored procedure langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian contoh penerapan gagasan stored procedure. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stored procedure tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme stored procedure langkah demi langkah dalam contoh penerapan gagasan stored procedure</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stored procedure, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — stored procedure — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan stored procedure. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stored procedure.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stored procedure, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan stored procedure yang memuat stored procedure: diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada stored procedure baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stored procedure diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stored procedure, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan stored procedure. Ruang subbab sebelumnya ("Besaran penentu dan hubungan dasar stored procedure") dan subbab berikutnya ("Penerapan stored procedure pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Besaran penentu dan hubungan dasar stored procedure" sebagai bekal masuk; tanpa bekal itu, stored procedure kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan stored procedure pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem BCNF memperketat syarat setiap determinan adalah kunci dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stored procedure ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kunci kandidat adalah calon kunci primer relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan stored procedure pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian contoh penerapan gagasan stored procedure. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil stored procedure dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan stored procedure pada kasus nyata dalam contoh penerapan gagasan stored procedure</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stored procedure, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — stored procedure — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan stored procedure. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stored procedure.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stored procedure, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan stored procedure yang memuat stored procedure: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada stored procedure baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stored procedure diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stored procedure, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan stored procedure. Ruang subbab sebelumnya ("Mekanisme stored procedure langkah demi langkah") dan subbab berikutnya ("Sejarah singkat pemahaman tentang stored procedure") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme stored procedure langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, stored procedure kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sejarah singkat pemahaman tentang stored procedure", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stored procedure ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Sejarah singkat pemahaman tentang stored procedure</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian contoh penerapan gagasan stored procedure. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok stored procedure tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sejarah singkat pemahaman tentang stored procedure dalam contoh penerapan gagasan stored procedure</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti stored procedure sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (stored procedure) diurai lebih dulu, sebab kekeliruan pada contoh penerapan gagasan stored procedure umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur stored procedure diringkas oleh pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi stored procedure pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus stored procedure dari awal sampai akhir: rumusan soal, penerapan pakem ERD memetakan entitas sebelum dekomposisi relasi pada stored procedure, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data stored procedure yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang stored procedure dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan stored procedure. Ruang subbab sebelumnya ("Penerapan stored procedure pada kasus nyata") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan stored procedure") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan stored procedure pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, stored procedure kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan stored procedure", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan transitif melanggar 3NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil stored procedure sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan stored procedure</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian contoh penerapan gagasan stored procedure. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai stored procedure — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan stored procedure dalam contoh penerapan gagasan stored procedure</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah stored procedure, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — stored procedure — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di contoh penerapan gagasan stored procedure, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks stored procedure.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada stored procedure, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang contoh penerapan gagasan stored procedure yang memuat stored procedure: diketahui dan ditanyakan ditulis lebih dulu, pakem kunci kandidat adalah calon kunci primer relasi diterapkan pada stored procedure baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada stored procedure diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada stored procedure, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam contoh penerapan gagasan stored procedure. Ruang subbab sebelumnya ("Sejarah singkat pemahaman tentang stored procedure") dan subbab berikutnya ("Sintesis sementara mengenai stored procedure") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Sejarah singkat pemahaman tentang stored procedure" sebagai bekal masuk; tanpa bekal itu, stored procedure kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai stored procedure", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada stored procedure ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (BCNF memperketat syarat setiap determinan adalah kunci); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis sementara mengenai stored procedure</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan stored procedure secara tepat dalam rangkaian contoh penerapan gagasan stored procedure. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil stored procedure dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai stored procedure dalam contoh penerapan gagasan stored procedure</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: butir yang diteruskan dari pokok ini ke subbab berikutnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti stored procedure sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — stored procedure — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam contoh penerapan gagasan stored procedure. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur stored procedure diringkas oleh pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi stored procedure pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus stored procedure dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada stored procedure, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data stored procedure yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang stored procedure dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam contoh penerapan gagasan stored procedure. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan stored procedure") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan stored procedure" sebagai bekal masuk; tanpa bekal itu, stored procedure kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal contoh penerapan gagasan stored procedure untuk dipakai pada bab berikutnya, "Aplikasi di industri (Oracle, PostgreSQL)". Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ERD memetakan entitas sebelum dekomposisi relasi; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil stored procedure sebagai bahan mentahnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Aplikasi di industri (Oracle, PostgreSQL)</h2></summary>

<p><em>Konteks bab:</em> Bab ini berada dalam buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian aplikasi di industri (Oracle, PostgreSQL) dan kedudukannya dalam bab ini; Bukti, data, dan contoh pendukung aplikasi di industri (Oracle, PostgreSQL); Penerapan aplikasi di industri (Oracle, PostgreSQL) pada kasus nyata; Salah tafsir yang lazim mengenai aplikasi di industri (Oracle, PostgreSQL). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan aplikasi di industri (Oracle, PostgreSQL) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian aplikasi di industri (Oracle, PostgreSQL) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (Oracle, PostgreSQL) secara tepat dalam rangkaian aplikasi di industri (Oracle, PostgreSQL). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai aplikasi di industri (Oracle — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian aplikasi di industri (Oracle dalam aplikasi di industri (Oracle, PostgreSQL)</li>
    <li>Pokok postgreSQL) pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (Oracle, PostgreSQL), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (aplikasi di industri (Oracle; postgreSQL)) diurai lebih dulu, sebab kekeliruan pada aplikasi di industri (Oracle, PostgreSQL) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (Oracle, PostgreSQL).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (Oracle, PostgreSQL), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri (Oracle, PostgreSQL) yang memuat aplikasi di industri (Oracle: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi di industri (Oracle, PostgreSQL) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (Oracle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (Oracle, PostgreSQL), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri (Oracle, PostgreSQL) dibatasi pada pokok judul subbab ini saja. Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung aplikasi di industri (Oracle, PostgreSQL)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, aplikasi di industri (Oracle, PostgreSQL) meletakkan bekal bagi seluruh rangkaian aplikasi di industri (Oracle, PostgreSQL). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung aplikasi di industri (Oracle, PostgreSQL)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung aplikasi di industri (Oracle, PostgreSQL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (Oracle, PostgreSQL) secara tepat dalam rangkaian aplikasi di industri (Oracle, PostgreSQL). Pada akhir subbab, pembaca sanggup membedakan aplikasi di industri (Oracle dari postgreSQL) dan memilih pendekatan yang tepat untuk masing-masing di dalam aplikasi di industri (Oracle, PostgreSQL).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam aplikasi di industri (Oracle, PostgreSQL)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung aplikasi di industri (Oracle pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (Oracle, PostgreSQL), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: normalisasi meniadakan anomali sisip, ubah, dan hapus. Istilah penyusunnya — aplikasi di industri (Oracle; postgreSQL) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di industri (Oracle, PostgreSQL). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (Oracle, PostgreSQL).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (Oracle, PostgreSQL), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri (Oracle, PostgreSQL) yang memuat aplikasi di industri (Oracle: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada aplikasi di industri (Oracle, PostgreSQL) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (Oracle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (Oracle, PostgreSQL), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri (Oracle, PostgreSQL) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian aplikasi di industri (Oracle, PostgreSQL) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan aplikasi di industri (Oracle, PostgreSQL) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian aplikasi di industri (Oracle, PostgreSQL) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (Oracle, PostgreSQL) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan aplikasi di industri (Oracle, PostgreSQL) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan parsial pada kunci melanggar 2NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan aplikasi di industri (Oracle, PostgreSQL) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (Oracle, PostgreSQL) secara tepat dalam rangkaian aplikasi di industri (Oracle, PostgreSQL). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (Oracle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan aplikasi di industri (Oracle dalam aplikasi di industri (Oracle, PostgreSQL)</li>
    <li>Pokok postgreSQL) pada kasus nyata pada subbab ini</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (Oracle, PostgreSQL), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (aplikasi di industri (Oracle; postgreSQL)) diurai lebih dulu, sebab kekeliruan pada aplikasi di industri (Oracle, PostgreSQL) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (Oracle, PostgreSQL).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (Oracle, PostgreSQL), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri (Oracle, PostgreSQL) yang memuat aplikasi di industri (Oracle: diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada aplikasi di industri (Oracle, PostgreSQL) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (Oracle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (Oracle, PostgreSQL), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri (Oracle, PostgreSQL) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung aplikasi di industri (Oracle, PostgreSQL)") dan subbab berikutnya ("Salah tafsir yang lazim mengenai aplikasi di industri (Oracle, PostgreSQL)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung aplikasi di industri (Oracle, PostgreSQL)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (Oracle, PostgreSQL) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai aplikasi di industri (Oracle, PostgreSQL)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri (Oracle, PostgreSQL) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kunci kandidat adalah calon kunci primer relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Salah tafsir yang lazim mengenai aplikasi di industri (Oracle, PostgreSQL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (Oracle, PostgreSQL) secara tepat dalam rangkaian aplikasi di industri (Oracle, PostgreSQL). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok aplikasi di industri (Oracle tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai aplikasi di industri (Oracle dalam aplikasi di industri (Oracle, PostgreSQL)</li>
    <li>Pokok postgreSQL) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (Oracle, PostgreSQL), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Istilah penyusunnya — aplikasi di industri (Oracle; postgreSQL) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di industri (Oracle, PostgreSQL). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (Oracle, PostgreSQL).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (Oracle, PostgreSQL), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri (Oracle, PostgreSQL) yang memuat aplikasi di industri (Oracle: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada aplikasi di industri (Oracle, PostgreSQL) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (Oracle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (Oracle, PostgreSQL), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam aplikasi di industri (Oracle, PostgreSQL). Ruang subbab sebelumnya ("Penerapan aplikasi di industri (Oracle, PostgreSQL) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai aplikasi di industri (Oracle, PostgreSQL)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan aplikasi di industri (Oracle, PostgreSQL) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (Oracle, PostgreSQL) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai aplikasi di industri (Oracle, PostgreSQL)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada aplikasi di industri (Oracle, PostgreSQL) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (normalisasi meniadakan anomali sisip, ubah, dan hapus); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai aplikasi di industri (Oracle, PostgreSQL)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan aplikasi di industri (Oracle, PostgreSQL) secara tepat dalam rangkaian aplikasi di industri (Oracle, PostgreSQL). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil aplikasi di industri (Oracle dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai aplikasi di industri (Oracle dalam aplikasi di industri (Oracle, PostgreSQL)</li>
    <li>Pokok postgreSQL) pada subbab ini</li>
    <li>Kerangka: ERD memetakan entitas sebelum dekomposisi relasi; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah aplikasi di industri (Oracle, PostgreSQL), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — aplikasi di industri (Oracle; postgreSQL) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam aplikasi di industri (Oracle, PostgreSQL). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks aplikasi di industri (Oracle, PostgreSQL).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada aplikasi di industri (Oracle, PostgreSQL), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang aplikasi di industri (Oracle, PostgreSQL) yang memuat aplikasi di industri (Oracle: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada aplikasi di industri (Oracle, PostgreSQL) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada aplikasi di industri (Oracle diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada aplikasi di industri (Oracle, PostgreSQL), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini aplikasi di industri (Oracle, PostgreSQL) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai aplikasi di industri (Oracle, PostgreSQL)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai aplikasi di industri (Oracle, PostgreSQL)" sebagai bekal masuk; tanpa bekal itu, aplikasi di industri (Oracle, PostgreSQL) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal aplikasi di industri (Oracle, PostgreSQL) untuk dipakai pada bab berikutnya, "Parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini; Mekanisme trigger (BEFORE/AFTER) langkah demi langkah; Penerapan trigger (BEFORE/AFTER) pada kasus nyata; Pertanyaan terbuka terkait trigger (BEFORE/AFTER). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian trigger (BEFORE/AFTER) dalam parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER)</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem ketergantungan parsial pada kunci melanggar 2NF diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER). Ruang subbab berikutnya ("Mekanisme trigger (BEFORE/AFTER) langkah demi langkah") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, trigger (BEFORE/AFTER) meletakkan bekal bagi seluruh rangkaian parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER). Ke depan, hasilnya diteruskan ke "Mekanisme trigger (BEFORE/AFTER) langkah demi langkah", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>B. Mekanisme trigger (BEFORE/AFTER) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil trigger (BEFORE/AFTER) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme trigger (BEFORE/AFTER) langkah demi langkah dalam parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER)</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — trigger (BEFORE/AFTER) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem ketergantungan parsial pada kunci melanggar 2NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini") dan subbab berikutnya ("Penerapan trigger (BEFORE/AFTER) pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian trigger (BEFORE/AFTER) dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Penerapan trigger (BEFORE/AFTER) pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada trigger (BEFORE/AFTER), kekeliruan khas pembaca adalah tertukar antara trigger (BEFORE/AFTER) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>C. Penerapan trigger (BEFORE/AFTER) pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan trigger (BEFORE/AFTER) pada kasus nyata dalam parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER)</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan transitif melanggar 3NF. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Mekanisme trigger (BEFORE/AFTER) langkah demi langkah") dan subbab berikutnya ("Pertanyaan terbuka terkait trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme trigger (BEFORE/AFTER) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada trigger (BEFORE/AFTER) ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (ketergantungan parsial pada kunci melanggar 2NF); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait trigger (BEFORE/AFTER) dalam parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ketergantungan parsial pada kunci melanggar 2NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: ERD memetakan entitas sebelum dekomposisi relasi. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem BCNF memperketat syarat setiap determinan adalah kunci sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Penerapan trigger (BEFORE/AFTER) pada kasus nyata") dan subbab berikutnya ("Sintesis sementara mengenai trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan trigger (BEFORE/AFTER) pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) dengan pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil trigger (BEFORE/AFTER) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai trigger (BEFORE/AFTER) dalam parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: besaran penentu hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Pembaca dikenalkan pada kosakata pokoknya — trigger (BEFORE/AFTER) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal parameter penentu dan sensitivitasnya pada trigger (BEFORE/AFTER) untuk dipakai pada bab berikutnya, "Bukti dan data mengenai trigger (BEFORE/AFTER)". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Bukti dan data mengenai trigger (BEFORE/AFTER)</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui mekanisme trigger (BEFORE/AFTER) langkah demi langkah; Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER); Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER); Pertanyaan terbuka terkait trigger (BEFORE/AFTER). Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan bukti dan data mengenai trigger (BEFORE/AFTER) sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Mekanisme trigger (BEFORE/AFTER) langkah demi langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian bukti dan data mengenai trigger (BEFORE/AFTER). Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai trigger (BEFORE/AFTER) — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok mekanisme trigger (BEFORE/AFTER) langkah demi langkah dalam bukti dan data mengenai trigger (BEFORE/AFTER)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: ketergantungan parsial pada kunci melanggar 2NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: trigger (BEFORE/AFTER) dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada trigger (BEFORE/AFTER) bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal trigger (BEFORE/AFTER) dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi bukti dan data mengenai trigger (BEFORE/AFTER) diambil kasus yang memuat trigger (BEFORE/AFTER), lalu trigger (BEFORE/AFTER) dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data trigger (BEFORE/AFTER) dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga trigger (BEFORE/AFTER) harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam bukti dan data mengenai trigger (BEFORE/AFTER). Ruang subbab berikutnya ("Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, trigger (BEFORE/AFTER) meletakkan bekal bagi seluruh rangkaian bukti dan data mengenai trigger (BEFORE/AFTER). Ke depan, hasilnya diteruskan ke "Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan bukti dan data mengenai trigger (BEFORE/AFTER) dengan pakem BCNF memperketat syarat setiap determinan adalah kunci; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada trigger (BEFORE/AFTER), kekeliruan khas pembaca adalah tertukar antara trigger (BEFORE/AFTER) dan pokok tetangga dalam bab yang sama, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>B. Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian bukti dan data mengenai trigger (BEFORE/AFTER). Pada akhir subbab, pembaca sanggup membedakan trigger (BEFORE/AFTER) dari pokok tetangga dalam bab yang sama dan memilih pendekatan yang tepat untuk masing-masing di dalam bukti dan data mengenai trigger (BEFORE/AFTER).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok bukti dalam bukti dan data mengenai trigger (BEFORE/AFTER)</li>
    <li>Pokok data pada subbab ini</li>
    <li>Pokok dan contoh pendukung trigger (BEFORE/AFTER) pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Pembaca dikenalkan pada kosakata pokoknya — trigger (BEFORE/AFTER) — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di bukti dan data mengenai trigger (BEFORE/AFTER), perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Mekanisme trigger (BEFORE/AFTER) langkah demi langkah") dan subbab berikutnya ("Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Mekanisme trigger (BEFORE/AFTER) langkah demi langkah" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>C. Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian bukti dan data mengenai trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok salah tafsir yang lazim mengenai trigger (BEFORE/AFTER) dalam bukti dan data mengenai trigger (BEFORE/AFTER)</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: ketergantungan transitif melanggar 3NF</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti trigger (BEFORE/AFTER) sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: kunci kandidat adalah calon kunci primer relasi. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur trigger (BEFORE/AFTER) diringkas oleh pakem kelompok berikut: ERD memetakan entitas sebelum dekomposisi relasi. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi trigger (BEFORE/AFTER) pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus trigger (BEFORE/AFTER) dari awal sampai akhir: rumusan soal, penerapan pakem ketergantungan transitif melanggar 3NF pada trigger (BEFORE/AFTER), sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data trigger (BEFORE/AFTER) yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang trigger (BEFORE/AFTER) dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER)") dan subbab berikutnya ("Pertanyaan terbuka terkait trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Bukti, data, dan contoh pendukung trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem ketergantungan parsial pada kunci melanggar 2NF; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil trigger (BEFORE/AFTER) sebagai bahan mentahnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Notasi pada trigger (BEFORE/AFTER) rawan disalahbaca ketika lambang yang sama dipakai untuk dua makna berbeda saat konteksnya bergeser di dalam bukti dan data mengenai trigger (BEFORE/AFTER). Subbab ini menegaskan kembali arti tiap lambang saat pertama muncul, menekankan pakem ERD memetakan entitas sebelum dekomposisi relasi, dan menutup dengan daftar kekeliruan tulis yang wajib dihindari pembaca.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian bukti dan data mengenai trigger (BEFORE/AFTER). Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok trigger (BEFORE/AFTER) tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait trigger (BEFORE/AFTER) dalam bukti dan data mengenai trigger (BEFORE/AFTER)</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — trigger (BEFORE/AFTER) — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam bukti dan data mengenai trigger (BEFORE/AFTER). Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: normalisasi meniadakan anomali sisip, ubah, dan hapus. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem BCNF memperketat syarat setiap determinan adalah kunci diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Di sini bukti dan data mengenai trigger (BEFORE/AFTER) dibatasi pada pokok judul subbab ini saja. Ruang subbab sebelumnya ("Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)") dan subbab berikutnya ("Sintesis sementara mengenai trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Salah tafsir yang lazim mengenai trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai trigger (BEFORE/AFTER)", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ERD memetakan entitas sebelum dekomposisi relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Sintesis sementara mengenai trigger (BEFORE/AFTER)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan trigger (BEFORE/AFTER) secara tepat dalam rangkaian bukti dan data mengenai trigger (BEFORE/AFTER). Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil trigger (BEFORE/AFTER) dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai trigger (BEFORE/AFTER) dalam bukti dan data mengenai trigger (BEFORE/AFTER)</li>
    <li>Kerangka: normalisasi meniadakan anomali sisip, ubah, dan hapus; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: pengertian dan kedudukan pokok ini dalam babnya</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah trigger (BEFORE/AFTER), dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (trigger (BEFORE/AFTER)) diurai lebih dulu, sebab kekeliruan pada bukti dan data mengenai trigger (BEFORE/AFTER) umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks trigger (BEFORE/AFTER).</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada trigger (BEFORE/AFTER), lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang bukti dan data mengenai trigger (BEFORE/AFTER) yang memuat trigger (BEFORE/AFTER): diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada trigger (BEFORE/AFTER) baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada trigger (BEFORE/AFTER) diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada trigger (BEFORE/AFTER), lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam bukti dan data mengenai trigger (BEFORE/AFTER). Ruang subbab sebelumnya ("Pertanyaan terbuka terkait trigger (BEFORE/AFTER)") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait trigger (BEFORE/AFTER)" sebagai bekal masuk; tanpa bekal itu, trigger (BEFORE/AFTER) kehilangan titik berangkatnya. Sebagai subbab penutup bab, pokok ini merangkum bekal bukti dan data mengenai trigger (BEFORE/AFTER) untuk dipakai pada bab berikutnya, "Sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure". Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure</h2></summary>

<p><em>Konteks bab:</em> Bab ini merupakan satu rangkaian bahasan dalam buku "Trigger, View, dan Stored Procedure" (Bidang Ilmu Komputer, cabang Basis Data dan Sains Data, kelompok Basis Data Relasional dan SQL). Isi bab bergerak melalui pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini; Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata; Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini; Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini. Uraian lengkapnya mengikuti Batas Cakupan buku yang tertulis pada awal berkas, dengan sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure sebagai benang merah bahasannya.</p>

  <details>
  <summary><h3>A. Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Tujuan ini terukur dari langkah tertulis yang lengkap pada soal setara mengenai sintesis — bukan dari jawaban akhir yang ditebak tanpa alasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pengertian sintesis dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Pokok kedudukannya dalam bab ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — normalisasi meniadakan anomali sisip, ubah, dan hapus. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: ketergantungan parsial pada kunci melanggar 2NF. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem ERD memetakan entitas sebelum dekomposisi relasi sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Ruang subbab berikutnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Sebagai subbab pembuka, sintesis dan pertanyaan terbuka buku ini meletakkan bekal bagi seluruh rangkaian sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Ke depan, hasilnya diteruskan ke "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure dengan pakem ketergantungan transitif melanggar 3NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  </details>

  <details>
  <summary><h3>B. Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Pembaca dinyatakan tuntas bila sanggup memeriksa kewajaran hasil sintesis dan menunjukkan letak kekeliruan pada pengerjaan yang sengaja dibuat menyimpang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok penerapan sintesis dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure</li>
    <li>Pokok pertanyaan terbuka buku ini pada kasus nyata pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; dimensi hitung terkait: kunci kandidat adalah calon kunci primer relasi</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: kunci kandidat adalah calon kunci primer relasi. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Ruang subbab sebelumnya ("Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini") dan subbab berikutnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pengertian sintesis dan pertanyaan terbuka buku ini dan kedudukannya dalam bab ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem ketergantungan transitif melanggar 3NF dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  <h4>Kesalahan umum</h4>
  <p>Kekeliruan yang paling sering muncul pada sintesis dan pertanyaan terbuka buku ini ialah melompat ke hitungan sebelum memeriksa syarat kaidah yang dipakai (kunci kandidat adalah calon kunci primer relasi); hasilnya tampak rapi padahal tidak berlaku. Subbab ini menandai titik periksa syarat itu secara eksplisit dan menampilkan satu pengerjaan keliru yang lalu diperbaiki baris demi baris.</p>

  </details>

  <details>
  <summary><h3>C. Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok batas keabsahan dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure</li>
    <li>Pokok kegagalan model sintesis pada subbab ini</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: ketergantungan transitif melanggar 3NF; kerangka kerja terkait: ERD memetakan entitas sebelum dekomposisi relasi</li>
    <li>Fokus bahasan: batas penggunaannya di luar konteks bab ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ERD memetakan entitas sebelum dekomposisi relasi. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: BCNF memperketat syarat setiap determinan adalah kunci. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem normalisasi meniadakan anomali sisip, ubah, dan hapus diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Ruang subbab sebelumnya ("Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata") dan subbab berikutnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Penerapan sintesis dan pertanyaan terbuka buku ini pada kasus nyata" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>D. Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Pada akhir subbab, pembaca sanggup membedakan sintesis dari pertanyaan terbuka buku ini dan memilih pendekatan yang tepat untuk masing-masing di dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok pertanyaan terbuka terkait sintesis dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: cara memeriksa kebenaran hasil pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan parsial pada kunci melanggar 2NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas pokok pada judulnya dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Ruang subbab sebelumnya ("Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Batas keabsahan dan kegagalan model sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem normalisasi meniadakan anomali sisip, ubah, dan hapus dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok teknik pengukuran yang terkait dengan sintesis dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: BCNF memperketat syarat setiap determinan adalah kunci; kerangka kerja terkait: normalisasi meniadakan anomali sisip, ubah, dan hapus</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisi kerja yang dipakai sejak subbab ini: sintesis dan pertanyaan terbuka buku ini dipahami mengikuti pakem kelompok Basis Data Relasional dan SQL — ERD memetakan entitas sebelum dekomposisi relasi. Unsur istilah yang menyusunnya (sintesis; pertanyaan terbuka buku ini) diurai lebih dulu, sebab kekeliruan pada sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure umumnya berawal dari istilah yang tertukar. Setiap lambang diperkenalkan bersama nama besaran dan satuannya, lalu dipertahankan maknanya sampai bab berakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pada sintesis dan pertanyaan terbuka buku ini bertumpu pada pakem kelompok ini: normalisasi meniadakan anomali sisip, ubah, dan hapus. Setiap pemakaiannya ditulis sebagai urutan langkah yang dapat diperiksa ulang oleh pembaca lain.</p>
  <ul>
    <li>Tulis ulang soal sintesis dan pertanyaan terbuka buku ini dengan kalimat sendiri: apa datanya, apa yang dicari.</li>
    <li>Periksa syarat berlakunya pakem pada data tersebut dan tuliskan alasan pemilihan kaidahnya di tepi pengerjaan.</li>
    <li>Kerjakan substitusi tahap demi tahap tanpa melompat baris, jaga konsistensi satuan dan tanda pada setiap baris.</li>
    <li>Tutup dengan uji balik: cocokkan hasil terhadap taksiran awal dan terhadap bunyi pertanyaan semula.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu contoh penuh membuka subbab ini: dari situasi sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure diambil kasus yang memuat sintesis, lalu sintesis dan pertanyaan terbuka buku ini dikerjakan mengikuti pakem ketergantungan transitif melanggar 3NF sampai diperoleh hasil yang ditafsirkan maknanya dalam situasi tersebut.</p>
  <ul>
    <li>Latihan meniru: selesaikan kasus sejajar dengan mengganti data sintesis dari contoh, tanpa mengubah urutan langkahnya.</li>
    <li>Latihan mengubah: susun ulang kasusnya sehingga sintesis dan pertanyaan terbuka buku ini harus dimulai dari besaran yang berbeda, dan jelaskan penyesuaian langkahnya.</li>
    <li>Latihan menilai: bandingkan dua pengerjaan yang sama-sama sampai ke jawaban; tentukan mana yang alasannya sah dan tulis dasar penilaiannya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Ruang subbab sebelumnya ("Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Pertanyaan terbuka terkait sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Dalam susunan cabang Basis Data dan Sains Data, subbab ini menempati simpul yang menghubungkan sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure dengan pakem ketergantungan parsial pada kunci melanggar 2NF; menguasainya membuat pakem-pakem tetangga dalam bab ini terbaca sebagai satu kesatuan.</p>

  <h4>Kesalahan umum</h4>
  <p>Pada sintesis dan pertanyaan terbuka buku ini, kekeliruan khas pembaca adalah tertukar antara sintesis dan pertanyaan terbuka buku ini, serta lalai menuliskan satuan atau tanda pada hasil antara. Karena itu subbab ini meletakkan dua pengerjaan berdampingan — yang keliru dan yang benar — dan meminta pembaca menemukan baris pertama yang menyimpang sebelum membaca perbaikannya.</p>

  </details>

  <details>
  <summary><h3>F. Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok perbandingan dengan pendekatan lain dalam sintesis dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; kerangka kerja terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: penerapannya pada contoh dalam bab yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Subbab ini membuka dengan menegaskan arti sintesis dan pertanyaan terbuka buku ini sebagaimana dirumuskan pakem kelompok Basis Data Relasional dan SQL: BCNF memperketat syarat setiap determinan adalah kunci. Pembaca dikenalkan pada kosakata pokoknya — sintesis; pertanyaan terbuka buku ini — beserta notasi penulisannya sebelum masuk ke pengerjaan. Bila satu lambang muncul dalam dua konteks di sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure, perbedaannya ditandai secara eksplisit agar tidak terbawa keliru ke subbab berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kaidah hitung yang mengatur sintesis dan pertanyaan terbuka buku ini diringkas oleh pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Subbab ini menurunkan kaidah itu dari definisi, lalu memakainya dalam prosedur baku berikut.</p>
  <ul>
    <li>Berangkat dari definisi sintesis dan pertanyaan terbuka buku ini pada label sebelumnya, tuliskan hubungan yang menghubungkan besaran diketahui dengan yang ditanyakan.</li>
    <li>Susun data ke bentuk yang diminta kaidah (samakan satuan, rapikan tanda, kelompokkan suku sejenis bila ada).</li>
    <li>Jalankan prosedur baris demi baris; di setiap pergantian baris, sebutkan kaidah yang dipakai agar pengerjaan dapat diaudit.</li>
    <li>Nilai hasil dengan dua cara: taksiran kewajaran dan pengerjaan balik dari jawaban menuju data awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh terpandu pada subbab ini menuntaskan satu kasus sintesis dari awal sampai akhir: rumusan soal, penerapan pakem kunci kandidat adalah calon kunci primer relasi pada sintesis dan pertanyaan terbuka buku ini, sampai penafsiran hasil — setiap baris hitungan diberi keterangan kaidah yang sedang dipakai.</p>
  <ul>
    <li>Kerjakan soal dengan pola contoh tetapi data sintesis yang baru; kunci hanya memuat hasil akhir, jadi langkah harus ditulis lengkap.</li>
    <li>Buat satu soal setara tentang sintesis dan pertanyaan terbuka buku ini dari konteks bab ini, tukarkan dengan pembaca lain, dan nilai pengerjaannya memakai daftar periksa subbab ini.</li>
    <li>Tutup subbab dengan satu soal campuran yang memadukan subbab ini dengan subbab sebelumnya dalam bab yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Ruang subbab sebelumnya ("Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini") dan subbab berikutnya ("Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Teknik pengukuran yang terkait dengan sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Ke depan, hasilnya diteruskan ke "Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini", yang memakai pokok ini sebagai langkah awal pengerjaannya. Kedudukan subbab ini pada cabang Basis Data dan Sains Data ditopang oleh pakem normalisasi meniadakan anomali sisip, ubah, dan hapus; dari simpul itulah jalur belajar diteruskan ke pokok lain yang memakai hasil sintesis dan pertanyaan terbuka buku ini sebagai bahan mentahnya.</p>

  </details>

  <details>
  <summary><h3>G. Sintesis sementara mengenai sintesis dan pertanyaan terbuka buku ini</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan subbab ini, pembaca mampu menjelaskan dan menggunakan sintesis dan pertanyaan terbuka buku ini secara tepat dalam rangkaian sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Keberhasilan subbab ini tampak ketika pembaca mengerjakan ulang pokok sintesis tanpa membuka contoh dan mampu menyebutkan syarat yang membuat pengerjaannya sah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pokok sintesis sementara mengenai sintesis dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure</li>
    <li>Pokok pertanyaan terbuka buku ini pada subbab ini</li>
    <li>Kerangka: kunci kandidat adalah calon kunci primer relasi; dimensi hitung terkait: BCNF memperketat syarat setiap determinan adalah kunci</li>
    <li>Fokus bahasan: kesalahan tafsir yang paling sering muncul pada pokok ini</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengertian pokok yang dikunci di subbab ini ialah sintesis dan pertanyaan terbuka buku ini, dibaca persis dalam pakem kelompok Basis Data Relasional dan SQL: ketergantungan parsial pada kunci melanggar 2NF. Istilah penyusunnya — sintesis; pertanyaan terbuka buku ini — didefinisikan satu per satu sebelum dipakai, dan istilah yang mirip tetapi berlainan makna ditegaskan batasnya terhadap pokok tetangga di dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Notasi serta singkatan ditulis lengkap saat pertama kali muncul (nama besaran, simbol, dan satuannya bila ada), kemudian dipakai secara konsisten sampai akhir bab; lambang yang sama tidak dibiarkan bergeser arti antar subbab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus tumpuan subbab ini adalah pakem kelompok berikut: ketergantungan transitif melanggar 3NF. Hubungan itu dipakai hanya setelah syarat pada data terpenuhi, bukan dihafal lepas dari konteks sintesis dan pertanyaan terbuka buku ini.</p>
  <ul>
    <li>Catat besaran yang diketahui dan yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lengkap dengan satuan dan tandanya.</li>
    <li>Tentukan kaidah dari pakem di atas yang syaratnya cocok dengan data; bila syaratnya tidak terpenuhi, kembali ke definisi pada label sebelumnya.</li>
    <li>Ganti nilai ke dalam rumus selangkah demi selangkah — satu baris untuk satu operasi — supaya titik kekeliruan mudah dilacak.</li>
    <li>Periksa hasil dengan taksiran kasar dan dengan memasukkannya kembali ke hubungan awal; hasil baru diterima bila kedua pemeriksaan itu lolos.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh yang dikerjakan sampai tuntas memakai sebuah soal terstruktur tentang sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure yang memuat sintesis: diketahui dan ditanyakan ditulis lebih dulu, pakem ERD memetakan entitas sebelum dekomposisi relasi diterapkan pada sintesis dan pertanyaan terbuka buku ini baris demi baris disertai alasan tiap langkah, dan hasil akhirnya ditafsirkan kembali ke bunyi soal — tidak berhenti pada angka.</p>
  <ul>
    <li>Soal tiruan: kerjakan kembali contoh dengan data pada sintesis diganti; selesaikan sebelum membuka pembahasan.</li>
    <li>Soal ubahan: tukar besaran yang ditanyakan pada sintesis dan pertanyaan terbuka buku ini, lalu tunjukkan langkah mana yang berubah karenanya.</li>
    <li>Soal penalaran: periksa pengerjaan teman yang disediakan di subbab ini, temukan baris pertamanya yang keliru, dan perbaiki dengan alasan tertulis.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Ruang lingkup subbab ini ialah pokok judulnya di dalam sintesis dan pertanyaan terbuka: trigger, View, dan Stored Procedure. Ruang subbab sebelumnya ("Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini") tidak dibahas ulang di sini, dan batasan umumnya mengikuti Batas Cakupan buku di awal berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Ke belakang, subbab ini memakai hasil "Perbandingan dengan pendekatan lain dalam sintesis dan pertanyaan terbuka buku ini" sebagai bekal masuk; tanpa bekal itu, sintesis dan pertanyaan terbuka buku ini kehilangan titik berangkatnya. Sebagai subbab penutup, pokok ini menjadi bekal akhir buku dan jembatan ke buku lain dalam kelompok Basis Data Relasional dan SQL. Pada peta cabang Basis Data dan Sains Data, pokok ini bertumpu pada pakem kunci kandidat adalah calon kunci primer relasi dan menjadi prasyarat membaca pakem lain dalam bab yang sama.</p>

  </details>

</details>
